"""
Pokemon Merchant Agent Executor for AP2 Integration
Este archivo conecta el Pokemon Merchant Agent con el framework AP2.
"""

import json
from pathlib import Path
from typing import Any

from google.adk.agents import AgentExecutor
from google.adk.sessions import EventLog, MessageContent, OutputMessage, Role, TextPart

from .agent import PokemonMerchantAgent
from .inventory import PokemonInventory


class PokemonMerchantExecutor(AgentExecutor):
    """
    Executor que integra el Pokemon Merchant con AP2.
    Maneja las solicitudes del Shopping Agent y responde con CartMandates.
    """

    def __init__(self):
        super().__init__()
        # Inicializar el inventario y el agente
        self.inventory = PokemonInventory()
        self.merchant = PokemonMerchantAgent(self.inventory)

    async def generate_response(
        self, prompt: MessageContent, event_log: EventLog
    ) -> MessageContent:
        """
        Genera una respuesta basada en el mensaje del usuario.
        
        Args:
            prompt: El mensaje del usuario
            event_log: El historial de eventos de la sesión
            
        Returns:
            MessageContent con la respuesta del merchant
        """
        # Extraer el texto del mensaje
        user_message = ""
        if prompt.parts:
            for part in prompt.parts:
                if hasattr(part, 'text'):
                    user_message += part.text
        
        user_message = user_message.lower().strip()
        
        # Buscar Pokémon mencionados en el mensaje
        response_text = ""
        cart_mandate = None
        
        # Palabras clave de búsqueda
        search_keywords = ["buscar", "encontrar", "mostrar", "ver", "lista", "quiero", "necesito"]
        buy_keywords = ["comprar", "adquirir", "obtener", "llevar"]
        
        # Determinar la intención del usuario
        is_search = any(keyword in user_message for keyword in search_keywords)
        is_buy = any(keyword in user_message for keyword in buy_keywords)
        
        # Extraer nombres de Pokémon comunes del mensaje
        # (simplificado - en producción usarías NLP)
        pokemon_names = []
        for pokemon in self.inventory.get_available_pokemon():
            if pokemon['nombre'] in user_message:
                pokemon_names.append(pokemon['nombre'])
        
        if is_buy and pokemon_names:
            # Crear un carrito con los Pokémon mencionados
            items = []
            for name in pokemon_names[:5]:  # Máximo 5 Pokémon por compra
                pokemon = next(
                    (p for p in self.inventory.get_available_pokemon() 
                     if p['nombre'] == name),
                    None
                )
                if pokemon:
                    items.append({
                        "pokemon_id": pokemon['numero'],
                        "quantity": 1
                    })
            
            if items:
                cart_mandate = self.merchant.create_cart_mandate(items)
                pokemon_list = ", ".join([
                    f"#{item['pokemon_id']:03d} {self.inventory.search_pokemon(str(item['pokemon_id']))[0]['nombre'].title()}"
                    for item in items
                ])
                response_text = (
                    f"¡Excelente elección! He preparado tu carrito con: {pokemon_list}. "
                    f"El total es ${cart_mandate.get('total', 0):.2f}. "
                    f"¿Deseas proceder con la compra?"
                )
            else:
                response_text = "No pude encontrar esos Pokémon en el inventario. ¿Quieres ver los disponibles?"
                
        elif is_search or pokemon_names:
            # Búsqueda de Pokémon
            if pokemon_names:
                results = []
                for name in pokemon_names[:10]:
                    found = self.inventory.search_pokemon(name)
                    results.extend(found)
            else:
                # Mostrar algunos Pokémon populares
                results = self.inventory.get_available_pokemon()[:10]
            
            if results:
                pokemon_list = "\n".join([
                    f"• #{p['numero']:03d} {p['nombre'].title()} - ${p['precio']:.2f} "
                    f"({p['inventario']['disponibles']} disponibles)"
                    for p in results[:10]
                ])
                response_text = (
                    f"Estos son los Pokémon disponibles:\n\n{pokemon_list}\n\n"
                    f"Dime cuál te gustaría comprar."
                )
            else:
                response_text = "No encontré Pokémon con ese criterio. ¿Quieres ver el catálogo completo?"
                
        else:
            # Mensaje de bienvenida/ayuda
            total_pokemon = len(self.inventory.get_available_pokemon())
            response_text = (
                f"¡Bienvenido a la Tienda Pokémon! Tengo {total_pokemon} Pokémon de primera generación disponibles. "
                f"Puedes pedirme que busque un Pokémon específico (ej: 'buscar pikachu') "
                f"o directamente decirme cuál quieres comprar (ej: 'quiero comprar un charizard')."
            )
        
        # Construir la respuesta
        response_parts = [TextPart(text=response_text)]
        
        # Si hay un CartMandate, agregarlo como parte adicional
        if cart_mandate:
            # En AP2, los CartMandates se manejan a través de herramientas/funciones
            # Por ahora, lo incluimos como texto JSON para demostración
            cart_json = json.dumps(cart_mandate, indent=2)
            response_parts.append(
                TextPart(text=f"\n\n[CartMandate generado]\n```json\n{cart_json}\n```")
            )
        
        return MessageContent(parts=response_parts)

    async def cleanup(self):
        """Limpieza de recursos al finalizar."""
        # Guardar el estado del inventario si es necesario
        pass


# Función de fábrica para AP2
def create_agent_executor() -> PokemonMerchantExecutor:
    """Crea una instancia del Pokemon Merchant Executor."""
    return PokemonMerchantExecutor()
