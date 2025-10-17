"""Pokemon Merchant Agent using AP2 Protocol.

This agent acts as a merchant selling Pokemon and integrates with the
AP2 (Agent Payments Protocol) to handle secure transactions.
"""

from typing import Any, Dict, List
from datetime import datetime, timezone
import uuid

from pokemon_merchant.inventory import PokemonInventory


class PokemonMerchantAgent:
    """Merchant agent for selling Pokemon using AP2 protocol."""

    def __init__(self):
        """Initialize the Pokemon merchant agent."""
        self.inventory = PokemonInventory()
        self.merchant_name = "PokeMart - Primera Generación"
        self.merchant_id = "pokemart_gen1"

    def search_products(self, query: str) -> List[Dict[str, Any]]:
        """Search for Pokemon products based on user query.

        Args:
            query: User's search query (e.g., "fire pokemon", "pikachu")

        Returns:
            List of matching products
        """
        results = self.inventory.search_pokemon(query)

        products = []
        for pokemon in results:  # Limit to top 10 results
            products.append(self._pokemon_to_product(pokemon))

        return products

    def get_product_details(self, product_id: str) -> Dict[str, Any]:
        """Get detailed information about a product.

        Args:
            product_id: Pokemon number as string

        Returns:
            Product details dictionary
        """
        try:
            numero = int(product_id)
            pokemon = self.inventory.get_pokemon_by_number(numero)
            if pokemon:
                return self._pokemon_to_product(pokemon)
        except ValueError:
            pass

        return {}

    def create_cart_mandate(
        self,
        items: List[Dict[str, Any]],
        shipping_address: Dict[str, str] = None
    ) -> Dict[str, Any]:
        """Create a CartMandate for the given items.

        This follows the AP2 specification for CartMandate structure.

        Args:
            items: List of items with product_id and quantity
            shipping_address: Optional shipping address

        Returns:
            CartMandate dictionary following AP2 spec
        """
        display_items = []
        total_amount = 0.0

        for item in items:
            product_id = item.get('product_id')
            quantity = item.get('quantity', 1)

            pokemon = self.inventory.get_pokemon_by_number(int(product_id))
            if not pokemon:
                continue

            item_price = pokemon['precio'] * quantity
            total_amount += item_price

            display_items.append({
                "label": (f"{pokemon['nombre'].capitalize()} "
                          f"(x{quantity})"),
                "amount": {
                    "currency": "USD",
                    "value": item_price
                }
            })

        cart_id = f"cart_pokemon_{uuid.uuid4().hex[:8]}"
        order_id = f"order_pokemon_{uuid.uuid4().hex[:8]}"

        cart_mandate = {
            "contents": {
                "id": cart_id,
                "user_signature_required": False,
                "payment_request": {
                    "method_data": [
                        {
                            "supported_methods": "CARD",
                            "data": {
                                "payment_processor_url":
                                    "http://localhost:8003/a2a/processor"
                            }
                        }
                    ],
                    "details": {
                        "id": order_id,
                        "displayItems": display_items,
                        "shipping_options": None,
                        "modifiers": None,
                        "total": {
                            "label": "Total",
                            "amount": {
                                "currency": "USD",
                                "value": total_amount
                            }
                        }
                    },
                    "options": {
                        "requestPayerName": False,
                        "requestPayerEmail": False,
                        "requestPayerPhone": False,
                        "requestShipping": False,
                        "shippingType": None
                    }
                }
            },
            "merchant_signature": self._sign_cart_mandate(cart_id),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "merchantName": self.merchant_name
        }

        return cart_mandate

    def process_payment(
        self,
        payment_mandate: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Process a payment mandate and update inventory.

        Args:
            payment_mandate: PaymentMandate from the shopping agent

        Returns:
            Payment result with status and transaction details
        """
        # Extract cart details
        try:
            cart_details = (payment_mandate
                            .get('payment_mandate_contents', {})
                            .get('payment_details_total', {}))
            total_value = cart_details.get('amount', {}).get('value', 0)

            # In a real implementation, you would:
            # 1. Verify the payment mandate signature
            # 2. Process the actual payment
            # 3. Reserve/update inventory
            # 4. Generate receipt

            transaction_id = f"txn_pokemon_{uuid.uuid4().hex[:8]}"

            return {
                "status": "SUCCESS",
                "transaction_id": transaction_id,
                "amount": total_value,
                "currency": "USD",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "merchant": self.merchant_name
            }

        except Exception as e:
            return {
                "status": "FAILED",
                "error": str(e),
                "timestamp": datetime.now(timezone.utc).isoformat()
            }

    def _pokemon_to_product(self, pokemon: Dict) -> Dict[str, Any]:
        """Convert Pokemon data to product format.

        Args:
            pokemon: Pokemon data from inventory

        Returns:
            Product dictionary
        """
        numero_padded = str(pokemon['numero']).zfill(3)
        disponibles = pokemon.get('inventario', {}).get('disponibles', 0)

        return {
            "id": str(pokemon['numero']),
            "name": pokemon['nombre'].capitalize(),
            "display_name": f"#{numero_padded} {pokemon['nombre'].capitalize()}",
            "price": pokemon['precio'],
            "currency": "USD",
            "available": disponibles > 0,
            "stock": disponibles,
            "description": (f"Pokémon de primera generación. "
                            f"{disponibles} unidades disponibles.")
        }

    def _sign_cart_mandate(self, cart_id: str) -> str:
        """Generate a signature for the cart mandate.

        In a production system, this would use proper cryptographic signing.

        Args:
            cart_id: Cart ID to sign

        Returns:
            Signature string
        """
        # Simplified signature for demo purposes
        return f"sig_merchant_pokemon_{cart_id}"
