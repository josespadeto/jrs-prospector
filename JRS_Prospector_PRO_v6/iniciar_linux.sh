#!/usr/bin/env bash
set -e

# 1. Garante que estamos na pasta do script
cd "$(dirname "$0")" || exit 1

# 2. Autocorreção de quebras de linha do Windows (CRLF -> LF)
# Isso impede o erro "bad interpreter: No such file or directory"
sed -i 's/\r$//' "$0" 2>/dev/null || true

echo "[JRS] Verificando ambiente Linux..."

# 3. Verifica se o Python 3 existe
if ! command -v python3 >/dev/null 2>&1; then
    echo "[ERRO CRÍTICO] python3 não encontrado no sistema."
    echo "Instale o Python 3 antes de continuar."
    exit 1
fi

# 4. Verifica se o módulo venv está disponível (Causa #1 de falha no Linux)
if ! python3 -c "import venv" >/dev/null 2>&1; then
    echo "[ERRO CRÍTICO] O módulo 'venv' do Python não está instalado."
    echo "Para corrigir, execute no terminal:"
    echo "  -> Debian/Ubuntu/Mint: sudo apt update && sudo apt install python3-venv python3-pip -y"
    echo "  -> Arch/EndeavourOS: sudo pacman -S python"
    echo "  -> Fedora: sudo dnf install python3-venv"
    exit 1
fi

echo "[JRS] Ambiente validado. Iniciando bootstrap..."
# 5. Executa o bootstrap com o python3 do sistema
python3 bootstrap.py
