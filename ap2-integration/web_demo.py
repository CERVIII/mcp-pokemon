#!/usr/bin/env python3.11
"""
Servidor web para demostración del Pokemon Merchant ADK Agent
Incluye interfaz web interactiva para probar el agente
"""

import asyncio
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

from pokemon_merchant.adk_agent import PokemonMerchantADKAgent

# Crear aplicación FastAPI
app = FastAPI(
    title="Pokemon Merchant ADK - Web Demo",
    description="Demostración web del Pokemon Merchant Agent Development Kit",
    version="1.0.0"
)

# Inicializar agente
agent = PokemonMerchantADKAgent()

# HTML de la interfaz web
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🎮 Pokemon Merchant ADK - Demo Web</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            max-width: 800px;
            width: 100%;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2em;
            margin-bottom: 10px;
        }
        
        .header p {
            opacity: 0.9;
        }
        
        .chat-container {
            height: 500px;
            overflow-y: auto;
            padding: 20px;
            background: #f5f5f5;
        }
        
        .message {
            margin-bottom: 20px;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(10px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .message.user {
            text-align: right;
        }
        
        .message.agent {
            text-align: left;
        }
        
        .message-bubble {
            display: inline-block;
            max-width: 70%;
            padding: 15px 20px;
            border-radius: 20px;
            word-wrap: break-word;
        }
        
        .message.user .message-bubble {
            background: #667eea;
            color: white;
            border-bottom-right-radius: 5px;
        }
        
        .message.agent .message-bubble {
            background: white;
            color: #333;
            border-bottom-left-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        
        .cart-info {
            background: #e8f5e9;
            border-left: 4px solid #4caf50;
            padding: 15px;
            margin-top: 10px;
            border-radius: 5px;
            font-size: 0.9em;
        }
        
        .cart-info strong {
            color: #2e7d32;
        }
        
        .input-container {
            padding: 20px;
            background: white;
            border-top: 1px solid #ddd;
            display: flex;
            gap: 10px;
        }
        
        #messageInput {
            flex: 1;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 25px;
            font-size: 1em;
            outline: none;
            transition: border-color 0.3s;
        }
        
        #messageInput:focus {
            border-color: #667eea;
        }
        
        #sendButton {
            padding: 15px 30px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 25px;
            font-size: 1em;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        
        #sendButton:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }
        
        #sendButton:active {
            transform: translateY(0);
        }
        
        .quick-actions {
            padding: 15px 20px;
            background: #f9f9f9;
            border-top: 1px solid #eee;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        
        .quick-button {
            padding: 8px 16px;
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
            border-radius: 20px;
            cursor: pointer;
            font-size: 0.9em;
            transition: all 0.3s;
        }
        
        .quick-button:hover {
            background: #667eea;
            color: white;
        }
        
        .status {
            padding: 10px 20px;
            background: #e3f2fd;
            text-align: center;
            font-size: 0.9em;
            color: #1976d2;
        }
        
        .timestamp {
            font-size: 0.8em;
            color: #999;
            margin-top: 5px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎮 Pokemon Merchant ADK</h1>
            <p>Agente inteligente de compra de Pokémon</p>
        </div>
        
        <div class="status" id="status">
            🟢 Conectado - Listo para chatear
        </div>
        
        <div class="quick-actions">
            <button class="quick-button" onclick="sendQuickMessage('ver pokémon disponibles')">
                📋 Ver Pokémon
            </button>
            <button class="quick-button" onclick="sendQuickMessage('buscar legendarios')">
                ⭐ Legendarios
            </button>
            <button class="quick-button" onclick="sendQuickMessage('quiero comprar mew')">
                🛒 Comprar Mew
            </button>
            <button class="quick-button" onclick="sendQuickMessage('buscar pikachu')">
                ⚡ Buscar Pikachu
            </button>
        </div>
        
        <div class="chat-container" id="chatContainer">
            <div class="message agent">
                <div class="message-bubble">
                    ¡Hola! Soy el asistente de Pokemon Merchant. 
                    Puedo ayudarte a buscar y comprar Pokémon de primera generación. 
                    ¿Qué te gustaría hacer?
                    <div class="timestamp" id="initial-timestamp"></div>
                </div>
            </div>
        </div>
        
        <div class="input-container">
            <input 
                type="text" 
                id="messageInput" 
                placeholder="Escribe tu mensaje aquí... (ej: 'quiero comprar mew')"
                onkeypress="handleKeyPress(event)"
            >
            <button id="sendButton" onclick="sendMessage()">Enviar</button>
        </div>
    </div>
    
    <script>
        let ws = null;
        
        function connect() {
            try {
                const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
                const wsUrl = protocol + '//' + window.location.host + '/ws';
                console.log('Conectando a:', wsUrl);
                
                ws = new WebSocket(wsUrl);
                
                ws.onopen = function() {
                    console.log('WebSocket conectado');
                    document.getElementById('status').innerHTML = '🟢 Conectado - Listo para chatear';
                    document.getElementById('status').style.background = '#e8f5e9';
                    document.getElementById('status').style.color = '#2e7d32';
                };
                
                ws.onclose = function() {
                    console.log('WebSocket desconectado');
                    document.getElementById('status').innerHTML = '🔴 Desconectado - Reconectando...';
                    document.getElementById('status').style.background = '#ffebee';
                    document.getElementById('status').style.color = '#c62828';
                    setTimeout(connect, 1000);
                };
                
                ws.onerror = function(error) {
                    console.error('Error de WebSocket:', error);
                };
                
                ws.onmessage = function(event) {
                    console.log('Mensaje recibido:', event.data);
                    const response = JSON.parse(event.data);
                    addMessage(response.message, 'agent', response);
                };
            } catch (error) {
                console.error('Error al conectar WebSocket:', error);
            }
        }
        
        function sendMessage() {
            console.log('sendMessage() llamado');
            const input = document.getElementById('messageInput');
            const message = input.value.trim();
            
            console.log('Mensaje:', message);
            console.log('WebSocket estado:', ws ? ws.readyState : 'null');
            
            if (!message) {
                console.log('Mensaje vacío, ignorando');
                return;
            }
            
            if (!ws) {
                console.error('WebSocket no inicializado');
                alert('WebSocket no conectado. Recargando página...');
                location.reload();
                return;
            }
            
            if (ws.readyState !== WebSocket.OPEN) {
                console.error('WebSocket no está abierto. Estado:', ws.readyState);
                alert('WebSocket no conectado. Estado: ' + ws.readyState);
                return;
            }
            
            try {
                console.log('Enviando mensaje...');
                addMessage(message, 'user');
                ws.send(JSON.stringify({ message: message }));
                input.value = '';
                console.log('Mensaje enviado correctamente');
            } catch (error) {
                console.error('Error al enviar mensaje:', error);
                alert('Error al enviar: ' + error.message);
            }
        }
        
        function sendQuickMessage(message) {
            console.log('sendQuickMessage:', message);
            document.getElementById('messageInput').value = message;
            sendMessage();
        }
        
        function handleKeyPress(event) {
            console.log('Tecla presionada:', event.key);
            if (event.key === 'Enter') {
                event.preventDefault();
                sendMessage();
            }
        }
        
        function addMessage(text, sender, data = null) {
            const container = document.getElementById('chatContainer');
            const messageDiv = document.createElement('div');
            messageDiv.className = 'message ' + sender;
            
            // Reemplazar saltos de línea
            const formattedText = text.replace(/\\n/g, '<br>');
            const timestamp = new Date().toLocaleTimeString();
            
            let content = '<div class="message-bubble">' +
                formattedText +
                '<div class="timestamp">' + timestamp + '</div>';
            
            // Si es una respuesta de compra exitosa
            if (data && data.type === 'cart_created' && data.cart_mandate) {
                const cart = data.cart_mandate;
                const total = cart.contents.payment_request.details.total.amount.value;
                const items = cart.contents.payment_request.details.displayItems;
                
                content += '<div class="cart-info">' +
                    '<strong>🛒 Carrito Creado</strong><br>' +
                    '<strong>Items:</strong><br>';
                
                items.forEach(function(item) {
                    content += '• ' + item.label + ': $' + item.amount.value + '<br>';
                });
                
                content += '<strong>Total: $' + total + '</strong><br>' +
                    '<small>ID: ' + cart.contents.id + '</small>' +
                    '</div>';
            }
            
            content += '</div>';
            messageDiv.innerHTML = content;
            container.appendChild(messageDiv);
            container.scrollTop = container.scrollHeight;
        }
        
        // Conectar al cargar la página
        window.addEventListener('DOMContentLoaded', function() {
            // Establecer timestamp inicial
            const initialTimestamp = document.getElementById('initial-timestamp');
            if (initialTimestamp) {
                initialTimestamp.textContent = new Date().toLocaleTimeString();
            }
            // Conectar WebSocket
            connect();
            // Dar foco al input
            document.getElementById('messageInput').focus();
        });
    </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
async def get_home():
    """Página principal con interfaz de chat."""
    return HTML_TEMPLATE


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """Endpoint WebSocket para chat en tiempo real."""
    await websocket.accept()
    
    try:
        while True:
            # Recibir mensaje del cliente
            data = await websocket.receive_text()
            message_data = json.loads(data)
            user_message = message_data.get("message", "")
            
            # Procesar con el agente
            response = await agent.handle_message(user_message)
            
            # Enviar respuesta
            await websocket.send_text(json.dumps(response))
            
    except WebSocketDisconnect:
        print("Cliente desconectado")
    except Exception as e:
        print(f"Error: {e}")
        await websocket.close()


@app.get("/health")
async def health_check():
    """Endpoint de salud."""
    return {
        "status": "healthy",
        "agent": agent.display_name,
        "pokemon_available": len(agent.inventory.get_available_pokemon()),
        "timestamp": datetime.now().isoformat()
    }


@app.get("/api/pokemon")
async def list_pokemon(limit: int = 20):
    """Lista Pokémon disponibles."""
    pokemon_list = agent.inventory.get_available_pokemon()[:limit]
    return {
        "count": len(pokemon_list),
        "pokemon": pokemon_list
    }


@app.post("/api/search")
async def search_pokemon(query: str):
    """Busca Pokémon."""
    results = agent.inventory.search_pokemon(query)
    return {
        "query": query,
        "count": len(results),
        "results": results
    }


def main():
    """Inicia el servidor web."""
    print("=" * 60)
    print("🎮 POKEMON MERCHANT ADK - WEB DEMO")
    print("=" * 60)
    print(f"✅ Agente: {agent.display_name}")
    print(f"📦 Pokémon disponibles: {len(agent.inventory.get_available_pokemon())}")
    print()
    print("🌐 Servidor web iniciando...")
    print("📍 URL: http://localhost:8002")
    print("📖 Documentación API: http://localhost:8002/docs")
    print()
    print("💡 Abre tu navegador en http://localhost:8002")
    print("=" * 60)
    print()
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8002,
        log_level="info"
    )


if __name__ == "__main__":
    main()
