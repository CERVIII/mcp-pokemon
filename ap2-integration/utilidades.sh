#!/bin/bash
# Comandos útiles para Pokemon Merchant + Gemini

echo "🎮 POKEMON MERCHANT - COMANDOS ÚTILES"
echo "====================================="
echo ""

# Función para mostrar el menú
show_menu() {
    echo "Selecciona una opción:"
    echo ""
    echo "1) 🚀 Iniciar servidor Gemini"
    echo "2) 🧪 Listar modelos Gemini disponibles"
    echo "3) 📊 Ver estado del inventario"
    echo "4) 🔑 Configurar API Key"
    echo "5) 🧹 Limpiar archivos temporales"
    echo "6) ❌ Salir"
    echo ""
}

# Función para iniciar servidor
start_server() {
    echo "🚀 Iniciando servidor Gemini..."
    ./start_gemini_http.sh
}

# Función para listar modelos
list_models() {
    echo "🧪 Listando modelos Gemini disponibles..."
    python3.11 << 'EOF'
import google.generativeai as genai
import os

genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))
print("\nModelos disponibles:")
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"  ✅ {m.name}")
EOF
}

# Función para ver inventario
check_inventory() {
    echo "📊 Estado del inventario..."
    python3.11 << 'EOF'
from pokemon_merchant.inventory import PokemonInventory

inv = PokemonInventory()
pokemon = inv.get_available_pokemon()
print(f"\n📦 Total Pokémon disponibles: {len(pokemon)}")
print(f"💰 Precio promedio: ${sum(p['precio'] for p in pokemon)/len(pokemon):.2f}")
print(f"🎯 Stock total: {sum(p['inventario']['disponibles'] for p in pokemon)}")
print(f"\n🏆 Pokémon más caros:")
for p in sorted(pokemon, key=lambda x: x['precio'], reverse=True)[:5]:
    print(f"  • {p['nombre'].title()}: ${p['precio']:.2f}")
EOF
}

# Función para configurar API Key
setup_api_key() {
    echo "🔑 Configurar API Key de Gemini"
    echo ""
    read -p "Introduce tu GOOGLE_API_KEY: " api_key
    echo "GOOGLE_API_KEY=$api_key" > .env
    export GOOGLE_API_KEY="$api_key"
    echo "✅ API Key guardada en .env"
}

# Función para limpiar
clean_temp() {
    echo "🧹 Limpiando archivos temporales..."
    rm -f *.pyc
    rm -rf __pycache__
    rm -rf pokemon_merchant/__pycache__
    find . -name "*.pyc" -delete
    find . -name "__pycache__" -type d -delete
    echo "✅ Archivos temporales eliminados"
}

# Loop principal
while true; do
    show_menu
    read -p "Opción: " choice
    echo ""
    
    case $choice in
        1) start_server ;;
        2) list_models ;;
        3) check_inventory ;;
        4) setup_api_key ;;
        5) clean_temp ;;
        6) echo "👋 Hasta luego!"; exit 0 ;;
        *) echo "❌ Opción inválida" ;;
    esac
    
    echo ""
    read -p "Presiona Enter para continuar..."
    clear
done
