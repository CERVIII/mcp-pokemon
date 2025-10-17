# 🎮 Pokemon Merchant - MCP + AP2 + Gemini AI# Pokemon Merchant Agent - AP2 Integration



Sistema de comercio de Pokémon de primera generación que integra:Este proyecto integra el sistema de ventas de Pokémon con el protocolo

- **MCP (Model Context Protocol)** - Servidor de herramientasAP2 (Agent Payments Protocol) de Google para habilitar pagos seguros

- **AP2 (Agent Payments Protocol)** - Protocolo de pagosmediante agentes de IA.

- **Google Gemini AI** - Inteligencia artificial conversacional

## 🎯 Características

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)

![Status](https://img.shields.io/badge/Status-Production-green.svg)- ✅ Merchant Agent compatible con AP2

![License](https://img.shields.io/badge/License-Educational-orange.svg)- ✅ Inventario de Pokémon de primera generación

- ✅ Creación de CartMandates según especificación AP2

## 🚀 Inicio Rápido- ✅ Servidor MCP para integración con agentes de compra

- ✅ Gestión automática de inventario

### 1. Instalar dependencias

```bash## 📋 Requisitos Previos

pip install google-generativeai fastapi uvicorn[standard]

```- Python 3.10 o superior

- El repositorio AP2 clonado localmente

### 2. Configurar API Key de Gemini- Node.js y npm (para el MCP original)

Obtén tu API key en: https://makersuite.google.com/app/apikey

## 🚀 Instalación

```bash

echo "GOOGLE_API_KEY=tu-api-key-aqui" > .env### 1. Instalar dependencias de Python

```

```bash

### 3. Iniciar el servidorcd ap2-integration

```bashpip install -r requirements.txt

./start_gemini_http.sh```

```

### 2. Verificar inventario de Pokémon

O usa el menú interactivo:

```bashEl sistema usa el archivo `pokemon-gen1.json` del directorio raíz.

./utilidades.shAsegúrate de que existe y contiene el inventario.

```

## 🎮 Uso

### 4. Abrir en navegador

Abre: **http://localhost:8005**### Opción 1: Como Servidor MCP (Standalone)



## ✨ CaracterísticasEjecuta el servidor MCP para interactuar con agentes:



### 🤖 Inteligencia Artificial```bash

- **Modelo**: Gemini 2.5 Flashpython -m pokemon_merchant.mcp_server

- **Comprensión natural**: Entiende español coloquial```

- **Contexto**: Mantiene el contexto de la conversación

El servidor expondrá las siguientes herramientas:

### 🛍️ Funcionalidades

- `search_pokemon_products`: Buscar Pokémon disponibles

**Buscar Pokémon**- `get_pokemon_product`: Obtener detalles de un Pokémon específico

```- `create_pokemon_cart`: Crear un carrito de compra (CartMandate)

👤 "muéstrame pokémon de fuego"- `list_available_pokemon`: Listar todos los Pokémon disponibles

👤 "necesito un pokémon legendario"

👤 "quiero ver pokémon de agua"### Opción 2: Integración con AP2

```

Para usar con el Shopping Agent de AP2:

**Comprar Pokémon**

```1. **Clonar el repositorio AP2:**

👤 "quiero comprar un Pikachu"

👤 "necesito Charizard y Blastoise"```bash

```git clone https://github.com/google-agentic-commerce/AP2.git

Genera CartMandates siguiendo el protocolo AP2cd AP2

```

**Listar Inventario**

```2. **Configurar API Key:**

👤 "muéstrame el catálogo"

👤 "qué pokémon tienes disponibles"```bash

```export GOOGLE_API_KEY='tu_api_key'

```

### 📊 Inventario

- 151 Pokémon de primera generaciónO crea un archivo `.env`:

- Precios dinámicos según rareza

- Control de stock en tiempo real```

GOOGLE_API_KEY='tu_api_key'

## 📁 Estructura del Proyecto```



```3. **Ejecutar el Pokemon Merchant Agent:**

ap2-integration/

├── pokemon_merchant/          # Módulo principalEn una terminal, desde el directorio `ap2-integration`:

│   ├── __init__.py

│   ├── inventory.py          # Gestión de inventario```bash

│   ├── agent.py              # Agente AP2python run_merchant.py

│   ├── gemini_agent.py       # Integración Gemini```

│   ├── mcp_server.py         # Servidor MCP

│   ├── http_server.py        # Servidor HTTPEsto iniciará el merchant agent en `http://localhost:8001`

│   └── config.py             # Configuración

├── web_gemini_http.py        # 🎯 Servidor web principal4. **Ejecutar el Shopping Agent de AP2:**

├── web_demo.py               # Demo ADK (sin Gemini)

├── test_adk_mew.py           # TestsEn otra terminal, desde el directorio AP2:

├── start_gemini_http.sh      # Script de inicio

├── utilidades.sh             # Menú de comandos```bash

├── pokemon-gen1.json         # Base de datoscd samples/python

├── requirements.txt          # Dependenciasbash scenarios/a2a/human-present/cards/run.sh

├── .env                      # API Keys (no commitear)```

├── .gitignore

└── README.md5. **Interactuar:**

```

Abre tu navegador en `http://0.0.0.0:8000` y di algo como:

## 🎯 Ejemplos de Uso- "Quiero comprar un Pikachu"

- "Buscar Pokémon tipo fuego"

### Búsqueda Natural- "Muéstrame Pokémon de primera generación"

```

👤 "quiero un pokémon fuerte de tipo dragón"## 🛠️ Estructura del Proyecto

🤖 Muestra: Dragonite, Dratini, Dragonair con precios

```

👤 "muéstrame los pokémon legendarios"ap2-integration/

🤖 Lista: Articuno, Zapdos, Moltres, Mewtwo, Mew├── pokemon_merchant/

```│   ├── __init__.py

│   ├── agent.py          # Lógica del merchant agent

### Compras con AP2│   ├── inventory.py      # Gestión de inventario

```│   └── mcp_server.py     # Servidor MCP

👤 "quiero comprar un Mew"├── requirements.txt      # Dependencias Python

🤖 Crea CartMandate:├── run_merchant.py       # Script para ejecutar el merchant

{└── README.md            # Este archivo

  "type": "CartMandate",```

  "contents": {

    "id": "cart_pokemon_xxxxx",## 📖 Ejemplos de Uso

    "payment_request": {

      "details": {### Buscar Pokémon

        "total": {"amount": {"value": "531.00"}},

        "displayItems": [{```python

          "label": "Mew (#151)",from pokemon_merchant.agent import PokemonMerchantAgent

          "amount": {"value": "531.00"}

        }]merchant = PokemonMerchantAgent()

      }results = merchant.search_products("pikachu")

    }print(results)

  }```

}

```### Crear un CartMandate



## 🔧 Configuración```python

items = [

### Variables de Entorno (.env)    {"product_id": "25", "quantity": 1},  # Pikachu

```bash    {"product_id": "1", "quantity": 2}     # Bulbasaur

GOOGLE_API_KEY=tu-api-key      # Requerido]

PORT=8005                       # Opcional (default: 8005)

```cart_mandate = merchant.create_cart_mandate(items)

print(cart_mandate)

### Cambiar Modelo de Gemini```

Edita `pokemon_merchant/gemini_agent.py` línea 52:

```python## 🔒 Seguridad

self.model = genai.GenerativeModel('gemini-2.5-flash')

# Otros modelos: gemini-2.5-pro, gemini-2.0-flash, etc.Este es un proyecto de demostración. En producción:

```

- Usa firmas criptográficas reales para CartMandates

## 🧪 Testing- Implementa autenticación y autorización adecuadas

- Usa HTTPS para todas las comunicaciones

### Ejecutar tests del ADK- Valida todos los inputs

```bash- Implementa rate limiting

python3.11 test_adk_mew.py

```## 🤝 Integración con AP2



Resultado esperado:Este merchant agent sigue la especificación AP2 y es compatible con:

```

✅ Test de compra de Mew- ✅ A2A Protocol para comunicación entre agentes

✅ Test de compra de Mewtwo- ✅ CartMandate según especificación AP2

✅ Test de compra de Charizard- ✅ PaymentMandate processing

✅ Test de compra de Pikachu- ✅ Credential Provider integration

```

## 📚 Referencias

### Probar ADK sin Gemini

```bash- [AP2 Protocol](https://ap2-protocol.net)

python3.11 web_demo.py- [AP2 GitHub](https://github.com/google-agentic-commerce/AP2)

# Abre: http://localhost:8002- [Model Context Protocol](https://modelcontextprotocol.io)

```- [A2A Protocol](https://a2a-protocol.org)



## 📚 Documentación## 📝 Licencia



- **[README_GEMINI.md](README_GEMINI.md)** - Guía completa de Gemini AIEste proyecto es de código abierto y está disponible para uso educativo

- **[ESTRUCTURA_ARCHIVOS.md](ESTRUCTURA_ARCHIVOS.md)** - Descripción detallada de archivosy de demostración.

- **[LIMPIEZA_COMPLETADA.md](LIMPIEZA_COMPLETADA.md)** - Cambios y limpieza recientes

## 🐛 Soporte

## 🔌 Modos de Operación

Para reportar problemas o solicitar funcionalidades, crea un issue

### 1. Servidor Web con Gemini (Recomendado)en el repositorio.

```bash

./start_gemini_http.sh---

# Puerto: 8005

# Usa: HTTP POST (compatible con todos los navegadores)Desarrollado con ❤️ para demostrar la integración de AP2 con sistemas

```de ventas personalizados.


### 2. Servidor MCP
```bash
python3.11 -m pokemon_merchant.mcp_server
# Puerto: 8001
# Protocolo: MCP (Model Context Protocol)
```

### 3. Servidor HTTP Simple
```bash
python3.11 -m pokemon_merchant.http_server
# Puerto: 8001
# Sin Gemini, solo operaciones básicas
```

### 4. Demo ADK
```bash
python3.11 web_demo.py
# Puerto: 8002
# Agent Development Kit sin IA
```

## 🛠️ Utilidades

### Menú Interactivo
```bash
./utilidades.sh
```

**Opciones disponibles:**
1. 🚀 Iniciar servidor Gemini
2. 🧪 Listar modelos Gemini disponibles
3. 📊 Ver estado del inventario
4. 🔑 Configurar API Key
5. 🧹 Limpiar archivos temporales

## 🐛 Solución de Problemas

### Error: "models/gemini-X is not found"
```bash
# Listar modelos disponibles con tu API key
./utilidades.sh  # Opción 2

# Actualizar modelo en gemini_agent.py
```

### Error: "GOOGLE_API_KEY no configurada"
```bash
# Configurar API key
./utilidades.sh  # Opción 4
# O manualmente:
echo "GOOGLE_API_KEY=tu-api-key" > .env
```

### Error: "No module named 'google.generativeai'"
```bash
pip install google-generativeai
# O instalar todas las dependencias:
pip install -r requirements.txt
```

### Error: WebSocket connection failed
**Solución**: El proyecto usa HTTP en lugar de WebSockets
```bash
# Asegúrate de usar web_gemini_http.py (puerto 8005)
./start_gemini_http.sh
```

## 📦 Dependencias

### Requeridas
```
google-generativeai>=0.3.0    # Gemini AI
fastapi>=0.104.0              # Framework web
uvicorn[standard]>=0.24.0     # Servidor ASGI
```

### Instalación
```bash
pip install -r requirements.txt
```

## 🚀 Arquitectura

### Flujo de Datos
```
Usuario → Web UI → FastAPI → Gemini Agent → Merchant Agent → Inventory
                        ↓
                   CartMandate (AP2)
```

### Componentes

1. **Web UI** (`web_gemini_http.py`)
   - Interfaz de chat
   - Comunicación HTTP

2. **Gemini Agent** (`gemini_agent.py`)
   - Procesamiento de lenguaje natural
   - Clasificación de intenciones
   - Extracción de entidades

3. **Merchant Agent** (`agent.py`)
   - Gestión de productos
   - Creación de CartMandates
   - Protocolo AP2

4. **Inventory** (`inventory.py`)
   - 151 Pokémon Gen 1
   - Búsqueda y filtrado
   - Control de stock

## 🎓 Conceptos Técnicos

### MCP (Model Context Protocol)
Protocolo para exponer herramientas a modelos de IA.

**Herramientas expuestas:**
- `list_available_pokemon` - Lista Pokémon disponibles
- `get_pokemon_product` - Obtiene detalles de un Pokémon
- `search_pokemon_products` - Busca Pokémon
- `create_pokemon_cart` - Crea carrito de compra

### AP2 (Agent Payments Protocol)
Protocolo de Google para pagos con agentes de IA.

**Estructura CartMandate:**
```json
{
  "type": "CartMandate",
  "contents": {
    "id": "cart_pokemon_xxxxx",
    "merchant": {"name": "PokeMart"},
    "payment_request": {
      "details": {
        "total": {...},
        "displayItems": [...]
      }
    }
  }
}
```

## 🤝 Contribuir

Este es un proyecto educativo que demuestra:
- ✅ Integración de protocolos MCP y AP2
- ✅ Uso de Gemini AI para NLP
- ✅ Arquitectura de agentes conversacionales
- ✅ Gestión de inventarios con IA

## 📄 Licencia

Proyecto educativo - Uso libre para aprendizaje

## 🔗 Enlaces Útiles

- [Google Gemini API](https://ai.google.dev/)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- [Agent Payments Protocol (AP2)](https://github.com/google/agent-payments-protocol)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

## 👥 Autor

Proyecto de integración MCP + AP2 + Gemini AI

---

**Última actualización**: 16 de octubre de 2025  
**Versión**: 2.0.0  
**Estado**: ✅ Producción  

Para más información, consulta la [documentación completa](README_GEMINI.md).
