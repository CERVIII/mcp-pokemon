"""
Pokemon Merchant Agent con Google Gemini
Integración del agente con Gemini para procesamiento de lenguaje natural
"""

import os
import json
from typing import Dict, Any, List

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    print("⚠️  google-generativeai no está instalado")
    print("   Instala con: pip install google-generativeai")

from .agent import PokemonMerchantAgent


class GeminiPokemonAgent:
    """
    Agente Pokemon Merchant potenciado con Gemini.
    """

    def __init__(self, api_key: str = None):
        """
        Inicializa el agente con Gemini.
        
        Args:
            api_key: API key de Google Gemini. 
                    Si no se proporciona, se busca en GOOGLE_API_KEY
        """
        self.merchant = PokemonMerchantAgent()
        
        # Configurar Gemini
        self.api_key = api_key or os.getenv('GOOGLE_API_KEY')
        
        if not GEMINI_AVAILABLE:
            raise ImportError(
                "google-generativeai no está instalado. "
                "Instala con: pip install google-generativeai"
            )
        
        if not self.api_key:
            raise ValueError(
                "API key de Gemini no encontrada. "
                "Proporciona api_key o configura GOOGLE_API_KEY"
            )
        
        # Configurar Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Sistema de instrucciones
        self.system_prompt = """Eres un asistente de tienda de Pokémon de primera generación.

Tu trabajo es ayudar a los usuarios a:
1. Buscar Pokémon por nombre, número o características
2. Crear carritos de compra con los Pokémon que quieren
3. Proporcionar información sobre los Pokémon disponibles

IMPORTANTE:
- Solo puedes vender Pokémon de primera generación (Gen 1, números 1-151)
- Debes extraer el nombre o número del Pokémon que el usuario menciona
- Si el usuario quiere comprar, extrae SOLO el nombre del Pokémon
- Responde de forma amigable y concisa

Formato de respuesta JSON:
{
    "action": "search" | "purchase" | "list" | "info",
    "pokemon_names": ["nombre1", "nombre2"],
    "message": "mensaje amigable para el usuario"
}

Ejemplos:
Usuario: "quiero comprar un pikachu"
Respuesta: {"action": "purchase", "pokemon_names": ["pikachu"], "message": "¡Excelente elección! Voy a preparar tu Pikachu."}

Usuario: "buscar legendarios"
Respuesta: {"action": "search", "pokemon_names": ["articuno", "zapdos", "moltres", "mewtwo", "mew"], "message": "Aquí están los Pokémon legendarios disponibles:"}

Usuario: "muéstrame pokémon de fuego"
Respuesta: {"action": "search", "pokemon_names": ["charmander", "charmeleon", "charizard", "vulpix", "ninetales", "growlithe", "arcanine", "ponyta", "rapidash", "magmar", "flareon", "moltres"], "message": "Estos son los Pokémon de tipo fuego:"}
"""
    
    async def process_message(self, user_message: str) -> Dict[str, Any]:
        """
        Procesa un mensaje del usuario usando Gemini.
        
        Args:
            user_message: Mensaje del usuario
            
        Returns:
            Dict con la respuesta y acciones a realizar
        """
        try:
            # Crear el prompt completo
            full_prompt = f"""{self.system_prompt}

Usuario: {user_message}

Responde SOLO con el JSON, sin texto adicional."""
            
            # Obtener respuesta de Gemini
            response = self.model.generate_content(full_prompt)
            
            # Parsear respuesta JSON
            try:
                # Limpiar la respuesta (remover markdown si existe)
                response_text = response.text.strip()
                if response_text.startswith('```json'):
                    response_text = response_text[7:]
                if response_text.startswith('```'):
                    response_text = response_text[3:]
                if response_text.endswith('```'):
                    response_text = response_text[:-3]
                response_text = response_text.strip()
                
                gemini_response = json.loads(response_text)
            except json.JSONDecodeError:
                # Si no se puede parsear, usar respuesta por defecto
                gemini_response = {
                    "action": "info",
                    "pokemon_names": [],
                    "message": response.text
                }
            
            # Ejecutar la acción correspondiente
            action = gemini_response.get('action', 'info')
            pokemon_names = gemini_response.get('pokemon_names', [])
            message = gemini_response.get('message', '')
            
            if action == 'purchase' and pokemon_names:
                return await self._handle_purchase(pokemon_names, message)
            elif action == 'search' and pokemon_names:
                return await self._handle_search(pokemon_names, message)
            elif action == 'list':
                return await self._handle_list(message)
            else:
                return {
                    'type': 'info',
                    'message': message
                }
                
        except Exception as e:
            return {
                'type': 'error',
                'message': f"Error al procesar: {str(e)}"
            }
    
    async def _handle_purchase(
        self, 
        pokemon_names: List[str], 
        ai_message: str
    ) -> Dict[str, Any]:
        """Maneja la compra de Pokémon."""
        items = []
        found_pokemon = []
        
        for name in pokemon_names[:5]:  # Máximo 5 por compra
            # Buscar el Pokémon
            results = self.merchant.inventory.search_pokemon(name)
            if results:
                pokemon = results[0]
                items.append({
                    'product_id': str(pokemon['numero']),
                    'quantity': 1
                })
                found_pokemon.append(pokemon['nombre'].title())
        
        if not items:
            return {
                'type': 'not_found',
                'message': (
                    "No encontré esos Pokémon en el inventario. "
                    "¿Quieres ver los disponibles?"
                )
            }
        
        # Crear CartMandate
        cart_mandate = self.merchant.create_cart_mandate(items)
        total = (cart_mandate['contents']['payment_request']
                ['details']['total']['amount']['value'])
        
        return {
            'type': 'cart_created',
            'message': (
                f"{ai_message}\n\n"
                f"Pokémon: {', '.join(found_pokemon)}\n"
                f"Total: ${total:.2f}"
            ),
            'cart_mandate': cart_mandate,
            'pokemon': found_pokemon
        }
    
    async def _handle_search(
        self, 
        pokemon_names: List[str], 
        ai_message: str
    ) -> Dict[str, Any]:
        """Maneja búsquedas de Pokémon."""
        results = []
        
        for name in pokemon_names:
            found = self.merchant.inventory.search_pokemon(name)
            results.extend(found)
        
        # Eliminar duplicados
        seen = set()
        unique_results = []
        for pokemon in results:
            if pokemon['numero'] not in seen:
                seen.add(pokemon['numero'])
                unique_results.append(pokemon)
        
        if not unique_results:
            # Mostrar algunos populares
            unique_results = self.merchant.inventory.get_available_pokemon()[:10]
        
        # Formatear lista
        pokemon_list = "\n".join([
            f"• #{p['numero']:03d} {p['nombre'].title()} - "
            f"${p['precio']:.2f} ({p['inventario']['disponibles']} "
            f"disponibles)"
            for p in unique_results[:15]
        ])
        
        return {
            'type': 'search_results',
            'message': f"{ai_message}\n\n{pokemon_list}",
            'results': unique_results[:15]
        }
    
    async def _handle_list(self, ai_message: str) -> Dict[str, Any]:
        """Lista Pokémon disponibles."""
        pokemon_list = self.merchant.inventory.get_available_pokemon()[:20]
        
        formatted_list = "\n".join([
            f"• #{p['numero']:03d} {p['nombre'].title()} - "
            f"${p['precio']:.2f}"
            for p in pokemon_list
        ])
        
        return {
            'type': 'list',
            'message': f"{ai_message}\n\n{formatted_list}",
            'pokemon': pokemon_list
        }


# Función auxiliar para crear el agente
def create_gemini_agent(api_key: str = None) -> GeminiPokemonAgent:
    """
    Crea una instancia del agente Gemini.
    
    Args:
        api_key: API key de Google Gemini (opcional)
        
    Returns:
        GeminiPokemonAgent configurado
    """
    return GeminiPokemonAgent(api_key=api_key)
