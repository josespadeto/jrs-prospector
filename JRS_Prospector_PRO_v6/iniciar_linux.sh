#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "[ERRO] python3 não encontrado."
  exit 1
fi

python3 bootstrap.py
