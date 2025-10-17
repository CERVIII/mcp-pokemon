#!/bin/bash
# Script para iniciar Pokemon Merchant con Gemini AI

echo "🎮 POKEMON MERCHANT + GEMINI AI"
echo "================================"
echo ""

# Verificar API Key
if [ -z "$GOOGLE_API_KEY" ]; then
    if [ -f .env ]; then
        export $(cat .env | xargs)
        echo "✅ API Key cargada desde .env"
    else
        echo "⚠️  GOOGLE_API_KEY no configurada"
        echo ""
        read -p "Introduce tu GOOGLE_API_KEY: " api_key
        export GOOGLE_API_KEY="$api_key"
        echo "GOOGLE_API_KEY=$api_key" > .env
        echo "✅ API Key guardada en .env"
    fi
fi

echo ""
echo "🚀 Iniciando servidor..."
echo "📍 URL: http://localhost:8005"
echo ""
echo "Presiona Ctrl+C para detener"
echo ""

python3.11 web_gemini_http.py
