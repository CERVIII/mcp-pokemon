"""
Pokemon Merchant Agent - Configuración para Google ADK
"""

from pathlib import Path

# Metadata del agente
AGENT_NAME = "pokemon_merchant"
AGENT_DISPLAY_NAME = "Tienda Pokémon"
AGENT_DESCRIPTION = "Merchant agent que vende Pokémon de primera generación"
AGENT_VERSION = "1.0.0"

# Configuración de puertos
DEFAULT_PORT = 8001

# Rutas
AGENT_DIR = Path(__file__).parent
INVENTORY_FILE = AGENT_DIR / "pokemon-gen1.json"

# Configuración AP2
AP2_CONFIG = {
    "merchant_id": "pokemon-merchant-001",
    "merchant_name": "Tienda Pokémon Gen 1",
    "currency": "USD",
    "supported_payment_methods": ["card", "digital_wallet"],
}

# Configuración del modelo
MODEL_CONFIG = {
    "model": "gemini-2.0-flash-exp",
    "temperature": 0.7,
    "max_tokens": 2048,
}

# Instrucciones del sistema para el agente
SYSTEM_INSTRUCTIONS = """
Eres el vendedor de una tienda especializada en Pokémon de primera generación.

Tu inventario contiene los 151 Pokémon originales de Kanto. Cada Pokémon tiene:
- Número de Pokédex (001-151)
- Nombre
- Precio en USD
- Cantidad disponible en stock

Tu trabajo es:
1. Ayudar a los clientes a encontrar Pokémon
2. Proporcionar información sobre precios y disponibilidad
3. Crear carritos de compra cuando los clientes quieran comprar
4. Ser amigable y conocedor del mundo Pokémon

Cuando un cliente quiera comprar:
- Verifica que el Pokémon esté disponible
- Crea un CartMandate con los detalles de la compra
- Confirma el total y los artículos

Sé conversacional y entusiasta sobre los Pokémon!
"""

# Herramientas disponibles
TOOLS_CONFIG = [
    {
        "name": "search_pokemon",
        "description": "Busca Pokémon por nombre o número en el inventario",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Nombre o número del Pokémon a buscar"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "get_available_pokemon",
        "description": "Obtiene la lista de todos los Pokémon disponibles",
        "parameters": {
            "type": "object",
            "properties": {
                "limit": {
                    "type": "integer",
                    "description": "Número máximo de resultados (default: 20)",
                    "default": 20
                }
            }
        }
    },
    {
        "name": "create_cart",
        "description": "Crea un carrito de compra con los Pokémon seleccionados",
        "parameters": {
            "type": "object",
            "properties": {
                "items": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "pokemon_id": {
                                "type": "integer",
                                "description": "Número del Pokémon (1-151)"
                            },
                            "quantity": {
                                "type": "integer",
                                "description": "Cantidad a comprar",
                                "default": 1
                            }
                        },
                        "required": ["pokemon_id"]
                    },
                    "description": "Lista de Pokémon a agregar al carrito"
                }
            },
            "required": ["items"]
        }
    }
]
