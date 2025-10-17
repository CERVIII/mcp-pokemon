# 🎮 Pokemon Merchant + Gemini AI

Sistema de comercio de Pokémon de primera generación integrado con Google Gemini AI y protocolo AP2.

## 🚀 Inicio Rápido

### Opción 1: Script de inicio automático (Recomendado)
```bash
./start_gemini_http.sh
```

### Opción 2: Inicio manual
```bash
export GOOGLE_API_KEY='tu-api-key'
python3.11 web_gemini_http.py
```

Abre tu navegador en: **http://localhost:8005**

## 📋 Requisitos

- Python 3.11
- Google Gemini API Key (obtén una en: https://makersuite.google.com/app/apikey)

### Dependencias Python
```bash
pip install google-generativeai fastapi uvicorn[standard]
```

## ✨ Características

### 🤖 Gemini AI
- **Modelo**: Gemini 2.5 Flash
- **Comprensión de lenguaje natural**: Entiende consultas en español
- **Procesamiento inteligente**: Extrae intenciones y nombres de Pokémon

### 🛒 Funcionalidades

1. **Buscar Pokémon**
   - Por nombre: "muéstrame a Pikachu"
   - Por tipo: "pokémon de fuego"
   - Por características: "pokémon legendarios"

2. **Comprar Pokémon**
   - "quiero comprar un Charizard"
   - "necesito Mew y Mewtwo"
   - Crea CartMandates siguiendo el protocolo AP2

3. **Listar disponibles**
   - "lista los pokémon disponibles"
   - "muéstrame el catálogo"

4. **Información**
   - "cuéntame sobre Dragonite"
   - "qué pokémon iniciales hay"

## 📁 Estructura del Proyecto

```
ap2-integration/
├── pokemon_merchant/           # Módulo principal
│   ├── inventory.py           # Gestión de inventario
│   ├── agent.py               # Agente comerciante AP2
│   ├── gemini_agent.py        # Integración con Gemini
│   ├── mcp_server.py          # Servidor MCP
│   └── http_server.py         # Servidor HTTP simple
├── web_gemini_http.py         # Servidor web con Gemini (HTTP)
├── start_gemini_http.sh       # Script de inicio
├── .env                       # API Keys (no commitear)
└── pokemon-gen1.json          # Datos de Pokémon
```

## 🎯 Ejemplos de Uso

### Consultas de búsqueda
```
Usuario: "muéstrame pokémon de agua"
Gemini: Lista todos los Pokémon de tipo agua disponibles

Usuario: "necesito un pokémon fuerte"
Gemini: Recomienda Pokémon legendarios o con stats altos
```

### Compras
```
Usuario: "quiero comprar un Pikachu"
Gemini: Crea un CartMandate con:
  - ID: cart_pokemon_xxxxx
  - Item: Pikachu (#025)
  - Precio: $XXX.XX
  - Protocolo: AP2
```

## 🔧 Configuración

### API Key de Gemini

**Opción 1**: Variable de entorno
```bash
export GOOGLE_API_KEY='tu-api-key'
```

**Opción 2**: Archivo `.env`
```bash
echo "GOOGLE_API_KEY=tu-api-key" > .env
```

## 📊 Inventario

- **151 Pokémon** de primera generación
- Precios dinámicos según rareza
- Control de stock disponible
- Búsqueda por nombre, tipo y número

## 🌐 Modos de Servidor

### 1. HTTP Mode (Actual - Recomendado)
- Puerto: 8005
- Archivo: `web_gemini_http.py`
- Usa: Peticiones HTTP POST
- Ventaja: Compatible con todos los navegadores

### 2. WebSocket Mode (Experimental)
- Puerto: 8003
- Archivo: `web_gemini.py`
- Usa: WebSocket bidireccional
- Nota: Puede tener problemas de conexión en algunos navegadores

### 3. Demo ADK
- Puerto: 8002
- Archivo: `web_demo.py`
- Usa: Agent Development Kit sin Gemini

## 📝 Notas Técnicas

### Modelo Gemini
- **Actual**: `gemini-2.5-flash`
- **Versiones anteriores probadas**: 
  - `gemini-pro` (no disponible)
  - `gemini-1.5-flash` (no disponible en todas las regiones)

### Protocolo AP2
El sistema genera CartMandates compatibles con AP2:
```json
{
  "type": "CartMandate",
  "contents": {
    "id": "cart_pokemon_xxxxx",
    "payment_request": {
      "details": {
        "total": {"amount": {"value": "XXX.XX"}},
        "displayItems": [...]
      }
    }
  }
}
```

## 🐛 Solución de Problemas

### Error: "models/gemini-X is not found"
→ El modelo ha cambiado de nombre. Actualiza `gemini_agent.py` línea 53 con un modelo disponible.

### Error: WebSocket connection failed
→ Usa el modo HTTP: `web_gemini_http.py`

### Error: 'GeminiPokemonAgent' object has no attribute 'inventory'
→ Ya corregido. Usar `self.merchant.inventory`

## 📄 Licencia

Proyecto educativo - Integración de MCP + AP2 + Gemini AI

---

**Desarrollado por**: Sistema Pokemon Merchant
**Última actualización**: 16 de octubre de 2025
