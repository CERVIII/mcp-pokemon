#!/usr/bin/env python3.11
"""
Servidor web para Pokemon Merchant con Gemini - VERSIÓN HTTP (sin WebSocket)
Usa polling HTTP en lugar de WebSockets para evitar problemas de conexión
"""

import os
import json
from datetime import datetime

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

try:
    from pokemon_merchant.gemini_agent import GeminiPokemonAgent
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

app = FastAPI(
    title="Pokemon Merchant + Gemini (HTTP)",
    description="Versión HTTP sin WebSockets",
    version="2.0.0"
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
agent = None
if GEMINI_AVAILABLE:
    api_key = os.getenv('GOOGLE_API_KEY')
    if api_key:
        try:
            agent = GeminiPokemonAgent(api_key=api_key)
            print("✅ Gemini Agent inicializado")
        except Exception as e:
            print(f"❌ Error al inicializar Gemini: {e}")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>🎮 Pokemon Merchant + Gemini AI</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            width: 100%;
            max-width: 800px;
            height: 90vh;
            display: flex;
            flex-direction: column;
        }
        .header {
            background: linear-gradient(135deg, #4285f4 0%, #ea4335 25%, #fbbc04 50%, #34a853 75%, #4285f4 100%);
            color: white;
            padding: 20px;
            border-radius: 20px 20px 0 0;
            text-align: center;
        }
        .status {
            padding: 10px;
            text-align: center;
            font-weight: bold;
        }
        .status.connected { background: #d4edda; color: #155724; }
        .status.disconnected { background: #f8d7da; color: #721c24; }
        .chat-container {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
            background: #f8f9fa;
        }
        .message {
            margin: 10px 0;
            display: flex;
        }
        .message.user { justify-content: flex-end; }
        .message.agent { justify-content: flex-start; }
        .message-bubble {
            max-width: 70%;
            padding: 12px 16px;
            border-radius: 18px;
            word-wrap: break-word;
        }
        .message.user .message-bubble {
            background: #4285f4;
            color: white;
        }
        .message.agent .message-bubble {
            background: white;
            color: #333;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        .input-container {
            padding: 20px;
            background: white;
            border-radius: 0 0 20px 20px;
            display: flex;
            gap: 10px;
        }
        #messageInput {
            flex: 1;
            padding: 12px;
            border: 2px solid #ddd;
            border-radius: 25px;
            font-size: 14px;
        }
        #sendButton {
            padding: 12px 24px;
            background: #4285f4;
            color: white;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-weight: bold;
        }
        #sendButton:hover { background: #357ae8; }
        #sendButton:disabled { background: #ccc; cursor: not-allowed; }
        .typing-indicator {
            display: none;
            padding: 10px;
            text-align: center;
            color: #666;
        }
        .typing-indicator.active { display: block; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎮 Pokemon Merchant</h1>
            <p>✨ Potenciado por Gemini AI (HTTP Mode)</p>
        </div>
        
        <div class="status connected" id="status">
            🟢 Listo para chatear
        </div>
        
        <div class="chat-container" id="chatContainer">
            <div class="message agent">
                <div class="message-bubble">
                    ¡Hola! Soy tu asistente Pokémon potenciado por Gemini AI.
                    Puedo ayudarte a encontrar y comprar Pokémon de primera generación.
                    ¿Qué te gustaría hacer?
                </div>
            </div>
        </div>
        
        <div class="typing-indicator" id="typingIndicator">
            ✨ Gemini está pensando...
        </div>
        
        <div class="input-container">
            <input 
                type="text" 
                id="messageInput" 
                placeholder="Escribe tu mensaje..."
                onkeypress="if(event.key==='Enter') sendMessage()"
            >
            <button id="sendButton" onclick="sendMessage()">Enviar</button>
        </div>
    </div>
    
    <script>
        async function sendMessage() {
            const input = document.getElementById('messageInput');
            const message = input.value.trim();
            
            if (!message) return;
            
            // Agregar mensaje del usuario
            addMessage(message, 'user');
            input.value = '';
            
            // Mostrar indicador de escritura
            document.getElementById('typingIndicator').classList.add('active');
            document.getElementById('sendButton').disabled = true;
            
            try {
                // Enviar petición HTTP
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message })
                });
                
                const data = await response.json();
                
                // Ocultar indicador
                document.getElementById('typingIndicator').classList.remove('active');
                document.getElementById('sendButton').disabled = false;
                
                // Agregar respuesta
                addMessage(data.message, 'agent');
                
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('typingIndicator').classList.remove('active');
                document.getElementById('sendButton').disabled = false;
                addMessage('❌ Error al procesar el mensaje', 'agent');
            }
        }
        
        function addMessage(text, sender) {
            const container = document.getElementById('chatContainer');
            const messageDiv = document.createElement('div');
            messageDiv.className = 'message ' + sender;
            
            const bubble = document.createElement('div');
            bubble.className = 'message-bubble';
            bubble.innerHTML = text.replace(/\\n/g, '<br>');
            
            messageDiv.appendChild(bubble);
            container.appendChild(messageDiv);
            container.scrollTop = container.scrollHeight;
        }
    </script>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse)
async def get_home():
    return HTML_TEMPLATE


@app.post("/chat")
async def chat(request: Request):
    """Endpoint HTTP para chat (sin WebSocket)"""
    if not agent:
        return JSONResponse({
            'type': 'error',
            'message': '⚠️ Gemini no está configurado. Configura GOOGLE_API_KEY.'
        })
    
    try:
        data = await request.json()
        user_message = data.get("message", "")
        
        if not user_message:
            return JSONResponse({'type': 'error', 'message': 'Mensaje vacío'})
        
        # Procesar con Gemini
        response = await agent.process_message(user_message)
        return JSONResponse(response)
        
    except Exception as e:
        print(f"Error: {e}")
        return JSONResponse({
            'type': 'error',
            'message': f'Error al procesar: {str(e)}'
        })


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "gemini_enabled": agent is not None,
        "mode": "HTTP polling (no WebSocket)",
        "timestamp": datetime.now().isoformat()
    }


def main():
    print("=" * 60)
    print("🎮 POKEMON MERCHANT + GEMINI AI (HTTP MODE)")
    print("=" * 60)
    print()
    print("🌐 Servidor iniciando en modo HTTP...")
    print("📍 URL: http://localhost:8005")
    print()
    print("💡 Esta versión usa HTTP en lugar de WebSockets")
    print("   para evitar problemas de conexión.")
    print("=" * 60)
    print()
    
    uvicorn.run(app, host="0.0.0.0", port=8005)


if __name__ == "__main__":
    main()
