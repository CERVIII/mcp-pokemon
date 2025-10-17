"""
Pokemon Merchant ADK Agent
Servidor compatible con Google ADK para integrarse con AP2
"""

import asyncio
import json
from typing import Any, Dict, List

from .inventory import PokemonInventory
from .agent import PokemonMerchantAgent
from .config import (
    AGENT_NAME,
    AGENT_DISPLAY_NAME,
    AGENT_DESCRIPTION,
    SYSTEM_INSTRUCTIONS,
    DEFAULT_PORT,
)


class PokemonMerchantADKAgent:
    """
    Agente Pokemon Merchant compatible con Google ADK.
    """

    def __init__(self):
        self.merchant = PokemonMerchantAgent()
        self.inventory = self.merchant.inventory
        self.name = AGENT_NAME
        self.display_name = AGENT_DISPLAY_NAME
        self.description = AGENT_DESCRIPTION
        self.system_instructions = SYSTEM_INSTRUCTIONS

    async def handle_message(self, message: str) -> Dict[str, Any]:
        """
        Procesa un mensaje del usuario y retorna una respuesta.

        Args:
            message: El mensaje del usuario

        Returns:
            Dict con la respuesta y posibles acciones
        """
        message_lower = message.lower()

        # Detectar intención
        if any(word in message_lower for word in [
            "buscar", "encontrar", "ver", "mostrar", "lista"
        ]):
            return await self._handle_search(message)

        elif any(word in message_lower for word in [
            "comprar", "quiero", "adquirir", "llevar"
        ]):
            return await self._handle_purchase(message)

        else:
            return self._handle_greeting()

    async def _handle_search(self, message: str) -> Dict[str, Any]:
        """Maneja búsquedas de Pokémon."""
        # Extraer términos de búsqueda
        words = message.lower().split()
        results = []

        # Buscar nombres de Pokémon en el mensaje
        for pokemon in self.inventory.get_available_pokemon():
            if pokemon['nombre'] in message.lower():
                results.append(pokemon)

        if not results:
            # Mostrar algunos populares
            results = self.inventory.get_available_pokemon()[:10]

        pokemon_list = "\n".join([
            f"• #{p['numero']:03d} {p['nombre'].title()} - "
            f"${p['precio']:.2f} ({p['inventario']['disponibles']} disponibles)"
            for p in results[:10]
        ])

        return {
            "type": "search_results",
            "message": f"Pokémon encontrados:\n\n{pokemon_list}\n\n"
                      f"¿Cuál te gustaría comprar?",
            "results": results[:10]
        }

    async def _handle_purchase(self, message: str) -> Dict[str, Any]:
        """Maneja solicitudes de compra."""
        # Extraer Pokémon mencionados
        items = []
        message_lower = message.lower()

        # Buscar por nombre o número
        for pokemon in self.inventory.inventory:
            nombre_lower = pokemon['nombre'].lower()
            if (nombre_lower in message_lower or
                    str(pokemon['numero']) in message or
                    f"#{pokemon['numero']}" in message):
                items.append({
                    "product_id": str(pokemon['numero']),
                    "quantity": 1
                })
                break  # Solo agregar el primero que coincida

        if not items:
            return {
                "type": "clarification_needed",
                "message": "¿Qué Pokémon te gustaría comprar? "
                          "Puedo mostrarte los disponibles si quieres."
            }

        # Crear CartMandate
        cart_mandate = self.merchant.create_cart_mandate(items)

        pokemon_names = ", ".join([
            self.inventory.search_pokemon(
                str(item['product_id'])
            )[0]['nombre'].title()
            for item in items
        ])

        total_value = (cart_mandate['contents']['payment_request']
                       ['details']['total']['amount']['value'])

        return {
            "type": "cart_created",
            "message": (f"¡Perfecto! He preparado tu carrito con: "
                        f"{pokemon_names}. "
                        f"Total: ${total_value:.2f}. "
                        f"¿Proceder con el pago?"),
            "cart_mandate": cart_mandate
        }

    def _handle_greeting(self) -> Dict[str, Any]:
        """Mensaje de bienvenida."""
        total = len(self.inventory.get_available_pokemon())
        return {
            "type": "greeting",
            "message": f"¡Bienvenido a la Tienda Pokémon! "
                      f"Tengo {total} Pokémon de primera generación "
                      f"disponibles. ¿Qué te gustaría hacer?\n\n"
                      f"Puedes:\n"
                      f"• Buscar un Pokémon específico\n"
                      f"• Ver Pokémon disponibles\n"
                      f"• Comprar tus favoritos"
        }

    def get_tools(self) -> List[Dict[str, Any]]:
        """Retorna las herramientas disponibles."""
        return [
            {
                "name": "search_pokemon",
                "description": "Busca Pokémon por nombre o número",
                "handler": self._search_tool
            },
            {
                "name": "create_cart",
                "description": "Crea un carrito de compra",
                "handler": self._create_cart_tool
            },
            {
                "name": "get_available",
                "description": "Lista Pokémon disponibles",
                "handler": self._get_available_tool
            }
        ]

    async def _search_tool(self, query: str) -> List[Dict[str, Any]]:
        """Tool: Buscar Pokémon."""
        return self.inventory.search_pokemon(query)

    async def _create_cart_tool(
        self, items: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Tool: Crear carrito."""
        return self.merchant.create_cart_mandate(items)

    async def _get_available_tool(
        self, limit: int = 20
    ) -> List[Dict[str, Any]]:
        """Tool: Obtener disponibles."""
        return self.inventory.get_available_pokemon()[:limit]


async def main():
    """Función principal para ejecutar el agente."""
    print(f"🎮 Iniciando {AGENT_DISPLAY_NAME}...")
    print(f"Puerto: {DEFAULT_PORT}")
    print(f"Descripción: {AGENT_DESCRIPTION}")

    agent = PokemonMerchantADKAgent()

    # Test interactivo
    print("\n" + "="*50)
    print("Modo de prueba interactivo")
    print("Escribe 'salir' para terminar")
    print("="*50 + "\n")

    while True:
        user_input = input("Usuario: ").strip()
        if user_input.lower() in ['salir', 'exit', 'quit']:
            break

        response = await agent.handle_message(user_input)
        print(f"\nAgente: {response['message']}\n")

        if response['type'] == 'cart_created':
            print("CartMandate generado:")
            print(json.dumps(response['cart_mandate'], indent=2))
            print()


if __name__ == "__main__":
    asyncio.run(main())
