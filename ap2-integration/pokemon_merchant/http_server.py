"""
Pokemon Merchant HTTP Server
Servidor FastAPI para integración con AP2 Shopping Agent
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import uvicorn

from pokemon_merchant.adk_agent import PokemonMerchantADKAgent

# Modelos de datos
class MessageRequest(BaseModel):
    text: str
    session_id: Optional[str] = None


class SearchRequest(BaseModel):
    query: str


class CartRequest(BaseModel):
    items: List[Dict[str, Any]]


# Inicializar FastAPI
app = FastAPI(
    title="Pokemon Merchant API",
    description="API del Pokemon Merchant para integración con AP2",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar agente
agent = PokemonMerchantADKAgent()


@app.get("/")
async def root():
    """Endpoint raíz."""
    return {
        "name": agent.display_name,
        "description": agent.description,
        "version": "1.0.0",
        "status": "online",
        "pokemon_available": len(agent.inventory.get_available_pokemon())
    }


@app.get("/health")
async def health():
    """Health check."""
    return {
        "status": "healthy",
        "agent": agent.name,
        "pokemon_count": len(agent.inventory.get_available_pokemon())
    }


@app.post("/message")
async def handle_message(request: MessageRequest):
    """
    Procesa un mensaje del usuario.
    Compatible con el flujo A2A de AP2.
    """
    try:
        response = await agent.handle_message(request.text)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/search")
async def search_pokemon(request: SearchRequest):
    """Busca Pokémon en el inventario."""
    try:
        results = agent.inventory.search_pokemon(request.query)
        return {
            "results": results,
            "count": len(results)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/pokemon")
async def list_pokemon(limit: int = 20, offset: int = 0):
    """Lista Pokémon disponibles."""
    try:
        all_pokemon = agent.inventory.get_available_pokemon()
        total = len(all_pokemon)
        pokemon_page = all_pokemon[offset:offset + limit]

        return {
            "results": pokemon_page,
            "total": total,
            "limit": limit,
            "offset": offset
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/pokemon/{pokemon_id}")
async def get_pokemon(pokemon_id: int):
    """Obtiene detalles de un Pokémon específico."""
    try:
        results = agent.inventory.search_pokemon(str(pokemon_id))
        if not results:
            raise HTTPException(
                status_code=404,
                detail=f"Pokémon #{pokemon_id} no encontrado"
            )
        return results[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/cart")
async def create_cart(request: CartRequest):
    """Crea un carrito de compra (CartMandate AP2)."""
    try:
        cart_mandate = agent.merchant.create_cart_mandate(request.items)
        return cart_mandate
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/inventory/stats")
async def inventory_stats():
    """Estadísticas del inventario."""
    all_pokemon = agent.inventory.pokemon_data

    total_pokemon = len(all_pokemon)
    available = sum(
        1 for p in all_pokemon
        if p['enVenta'] and p['inventario']['disponibles'] > 0
    )
    total_stock = sum(p['inventario']['total'] for p in all_pokemon)
    total_sold = sum(p['inventario']['vendidos'] for p in all_pokemon)

    prices = [p['precio'] for p in all_pokemon if p['enVenta']]
    avg_price = sum(prices) / len(prices) if prices else 0

    return {
        "total_pokemon": total_pokemon,
        "available_for_sale": available,
        "total_stock": total_stock,
        "total_sold": total_sold,
        "average_price": round(avg_price, 2),
        "min_price": min(prices) if prices else 0,
        "max_price": max(prices) if prices else 0
    }


def main():
    """Ejecuta el servidor."""
    import sys

    port = 8001  # Puerto por defecto para merchant en AP2
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print(f"Puerto inválido: {sys.argv[1]}, usando 8001")

    print("=" * 60)
    print(f"🎮 {agent.display_name} - HTTP Server")
    print("=" * 60)
    print(f"Puerto: {port}")
    print(f"Pokémon disponibles: "
          f"{len(agent.inventory.get_available_pokemon())}")
    print()
    print("Endpoints disponibles:")
    print(f"  • http://localhost:{port}/")
    print(f"  • http://localhost:{port}/health")
    print(f"  • http://localhost:{port}/message")
    print(f"  • http://localhost:{port}/search")
    print(f"  • http://localhost:{port}/pokemon")
    print(f"  • http://localhost:{port}/cart")
    print()
    print("Documentación interactiva:")
    print(f"  • http://localhost:{port}/docs")
    print("=" * 60)
    print()

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
        log_level="info"
    )


if __name__ == "__main__":
    main()
