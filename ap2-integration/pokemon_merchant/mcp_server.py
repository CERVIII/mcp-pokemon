"""MCP Server for Pokemon Merchant Agent.

This MCP server exposes tools for searching and purchasing Pokemon
using the AP2 protocol.
"""

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
import mcp.types as types
from mcp.server.stdio import stdio_server
import json

from pokemon_merchant.agent import PokemonMerchantAgent
from pokemon_merchant.inventory import PokemonInventory


# Initialize the Pokemon merchant agent
merchant = PokemonMerchantAgent()
server = Server("pokemon-merchant")


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """List available tools for the Pokemon merchant."""
    return [
        types.Tool(
            name="search_pokemon_products",
            description=(
                "Search for Pokemon products available for purchase. "
                "Returns a list of Pokemon with their prices and stock."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": (
                            "Search query (Pokemon name, number, or type)"
                        )
                    }
                },
                "required": ["query"]
            }
        ),
        types.Tool(
            name="get_pokemon_product",
            description=(
                "Get detailed information about a specific Pokemon product "
                "by its number."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "product_id": {
                        "type": "string",
                        "description": "Pokemon number (1-151)"
                    }
                },
                "required": ["product_id"]
            }
        ),
        types.Tool(
            name="create_pokemon_cart",
            description=(
                "Create a shopping cart (CartMandate) for Pokemon purchase. "
                "This follows the AP2 protocol specification."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "items": {
                        "type": "array",
                        "description": "List of items to purchase",
                        "items": {
                            "type": "object",
                            "properties": {
                                "product_id": {
                                    "type": "string",
                                    "description": "Pokemon number"
                                },
                                "quantity": {
                                    "type": "integer",
                                    "description": "Quantity to purchase",
                                    "default": 1
                                }
                            },
                            "required": ["product_id"]
                        }
                    }
                },
                "required": ["items"]
            }
        ),
        types.Tool(
            name="list_available_pokemon",
            description=(
                "List all Pokemon currently available for purchase with "
                "their prices and stock levels."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of Pokemon to return",
                        "default": 20
                    }
                },
                "required": []
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(
    name: str,
    arguments: dict
) -> list[types.TextContent]:
    """Handle tool calls for the Pokemon merchant."""

    if name == "search_pokemon_products":
        query = arguments.get("query", "")
        results = merchant.search_products(query)

        if not results:
            return [types.TextContent(
                type="text",
                text=f"No se encontraron Pokemon para: '{query}'"
            )]

        response = "🎮 POKÉMON DISPONIBLES\n"
        response += "━" * 50 + "\n\n"

        for product in results:
            response += (
                f"#{product['id'].zfill(3)} "
                f"{product['display_name']}\n"
                f"💰 Precio: ${product['price']}\n"
                f"📦 Stock: {product['stock']} unidades\n"
                f"{product['description']}\n\n"
            )

        return [types.TextContent(type="text", text=response)]

    elif name == "get_pokemon_product":
        product_id = arguments.get("product_id", "")
        product = merchant.get_product_details(product_id)

        if not product:
            return [types.TextContent(
                type="text",
                text=f"No se encontró el Pokemon #{product_id}"
            )]

        response = (
            f"🎮 {product['display_name']}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"💰 Precio: ${product['price']}\n"
            f"📦 Stock disponible: {product['stock']} unidades\n"
            f"✅ Estado: {'Disponible' if product['available'] else 'Agotado'}\n\n"
            f"{product['description']}"
        )

        return [types.TextContent(type="text", text=response)]

    elif name == "create_pokemon_cart":
        items = arguments.get("items", [])

        if not items:
            return [types.TextContent(
                type="text",
                text="❌ Error: No se especificaron items para el carrito"
            )]

        cart_mandate = merchant.create_cart_mandate(items)

        response = (
            "🛒 CARRITO DE COMPRA CREADO\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            "📋 Items:\n"
        )

        for item in cart_mandate['contents']['payment_request']['details']['displayItems']:
            response += f"  • {item['label']}: ${item['amount']['value']}\n"

        total = (cart_mandate['contents']['payment_request']
                 ['details']['total']['amount']['value'])
        response += f"\n💰 TOTAL: ${total}\n\n"
        response += f"🆔 Cart ID: {cart_mandate['contents']['id']}\n"
        response += f"📅 Timestamp: {cart_mandate['timestamp']}\n\n"
        response += "✅ CartMandate listo para el proceso de pago AP2\n\n"
        response += "📄 CartMandate completo (JSON):\n"
        response += "```json\n"
        response += json.dumps(cart_mandate, indent=2, ensure_ascii=False)
        response += "\n```"

        return [types.TextContent(type="text", text=response)]

    elif name == "list_available_pokemon":
        limit = arguments.get("limit", 20)
        available = merchant.inventory.get_available_pokemon(limit)

        if not available:
            return [types.TextContent(
                type="text",
                text="❌ No hay Pokemon disponibles en este momento"
            )]

        response = (
            f"🎮 POKEMON DISPONIBLES ({len(available)} resultados)\n"
            "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        )

        for pokemon in available:
            info = merchant.inventory.format_pokemon_info(pokemon)
            response += f"  • {info}\n"

        return [types.TextContent(type="text", text=response)]

    else:
        raise ValueError(f"Unknown tool: {name}")


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="pokemon-merchant",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                )
            )
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
