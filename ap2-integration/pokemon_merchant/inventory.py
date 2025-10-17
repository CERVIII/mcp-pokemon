"""Pokemon inventory management."""
import json
from pathlib import Path
from typing import Dict, List, Optional


class PokemonInventory:
    """Manages Pokemon inventory for the merchant."""
    
    def __init__(self, inventory_file: str = "pokemon-gen1.json"):
        """Initialize inventory from JSON file."""
        # Ruta al archivo de inventario (en el directorio raíz del proyecto)
        base_path = Path(__file__).parent.parent.parent
        self.inventory_path = base_path / inventory_file
        self.inventory: List[Dict] = []
        self.load_inventory()
    
    def load_inventory(self) -> None:
        """Load Pokemon inventory from JSON file."""
        try:
            with open(self.inventory_path, 'r', encoding='utf-8') as f:
                self.inventory = json.load(f)
            print(f"✅ Inventario cargado: {len(self.inventory)} Pokémon disponibles")
        except FileNotFoundError:
            print(f"❌ Error: No se encontró el archivo {self.inventory_path}")
            self.inventory = []
        except json.JSONDecodeError as e:
            print(f"❌ Error al parsear JSON: {e}")
            self.inventory = []
    
    def search_pokemon(self, query: str) -> List[Dict]:
        """Search Pokemon by name, number, or partial match.
        
        Args:
            query: Search query (name, number, or partial match)
            
        Returns:
            List of matching Pokemon
        """
        query_lower = query.lower().strip()
        results = []
        
        for pokemon in self.inventory:
            # Skip if not for sale
            if not pokemon.get('enVenta', False):
                continue
            
            # Skip if no stock available
            if pokemon.get('inventario', {}).get('disponibles', 0) <= 0:
                continue
            
            # Match by number (exact or padded)
            numero_str = str(pokemon['numero'])
            numero_padded = numero_str.zfill(3)
            
            # Match by name (exact or partial)
            nombre = pokemon['nombre'].lower()
            
            if (query_lower == nombre or 
                query_lower in nombre or
                query_lower == numero_str or
                query_lower == numero_padded):
                results.append(pokemon)
        
        return results
    
    def get_pokemon_by_number(self, numero: int) -> Optional[Dict]:
        """Get Pokemon by its number.
        
        Args:
            numero: Pokemon number (1-151)
            
        Returns:
            Pokemon data or None if not found
        """
        for pokemon in self.inventory:
            if pokemon['numero'] == numero:
                return pokemon
        return None
    
    def get_available_pokemon(self, limit: int = 20) -> List[Dict]:
        """Get list of available Pokemon for sale.
        
        Args:
            limit: Maximum number of Pokemon to return
            
        Returns:
            List of available Pokemon
        """
        available = []
        for pokemon in self.inventory:
            if (pokemon.get('enVenta', False) and 
                pokemon.get('inventario', {}).get('disponibles', 0) > 0):
                available.append(pokemon)
                if len(available) >= limit:
                    break
        return available
    
    def reserve_pokemon(self, numero: int, quantity: int = 1) -> bool:
        """Reserve Pokemon units for purchase.
        
        Args:
            numero: Pokemon number
            quantity: Number of units to reserve
            
        Returns:
            True if reservation successful, False otherwise
        """
        pokemon = self.get_pokemon_by_number(numero)
        if not pokemon:
            return False
        
        disponibles = pokemon.get('inventario', {}).get('disponibles', 0)
        if disponibles < quantity:
            return False
        
        # Update inventory
        pokemon['inventario']['disponibles'] -= quantity
        pokemon['inventario']['vendidos'] += quantity
        
        # Save to file
        self.save_inventory()
        return True
    
    def save_inventory(self) -> None:
        """Save inventory to JSON file."""
        try:
            with open(self.inventory_path, 'w', encoding='utf-8') as f:
                json.dump(self.inventory, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"❌ Error al guardar inventario: {e}")
    
    def format_pokemon_info(self, pokemon: Dict) -> str:
        """Format Pokemon information for display.
        
        Args:
            pokemon: Pokemon data dictionary
            
        Returns:
            Formatted string with Pokemon info
        """
        numero_padded = str(pokemon['numero']).zfill(3)
        nombre_cap = pokemon['nombre'].capitalize()
        precio = pokemon['precio']
        disponibles = pokemon.get('inventario', {}).get('disponibles', 0)
        
        info = f"#{numero_padded} {nombre_cap} - ${precio}"
        
        if disponibles <= 2:
            info += f" ⚠️ ¡Solo quedan {disponibles}!"
        elif disponibles <= 5:
            info += f" ({disponibles} disponibles)"
        
        return info
