#!/bin/bash

# Script para iniciar o servidor Reflex localmente

echo "🚀 Iniciando servidor Reflex..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Ativa o ambiente virtual
source ../../.venv/bin/activate
pip install -r requirements.txt --upgrade

# Inicia o servidor
echo "✅ Ambiente pronto!"
echo ""
echo "A aplicação estará disponível em: http://localhost:3000"
echo "Para parar o servidor, pressione Ctrl+C"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

reflex run
