#!/usr/bin/env bash
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"
APPS_DIR="$HOME/.local/share/applications"
DESKTOP_FILE="$APPS_DIR/jrs-prospector.desktop"

mkdir -p "$APPS_DIR"

printf '%s\n' \
  '[Desktop Entry]' \
  'Type=Application' \
  'Name=JRS Prospector 5.4' \
  'Comment=Abrir JRS Prospector 5.4 - Lista de Nichos' \
  "Exec=bash \"$ROOT/iniciar_linux.sh\"" \
  "Path=$ROOT" \
  'Terminal=true' \
  'Icon=system-search' \
  'Categories=Office;Network;' \
  'StartupNotify=true' > "$DESKTOP_FILE"

chmod +x "$DESKTOP_FILE" "$ROOT/iniciar_linux.sh"

if [ -d "$HOME/Desktop" ]; then
  cp "$DESKTOP_FILE" "$HOME/Desktop/JRS-Prospector.desktop"
  chmod +x "$HOME/Desktop/JRS-Prospector.desktop"
elif [ -d "$HOME/Área de Trabalho" ]; then
  cp "$DESKTOP_FILE" "$HOME/Área de Trabalho/JRS-Prospector.desktop"
  chmod +x "$HOME/Área de Trabalho/JRS-Prospector.desktop"
fi

echo "[OK] JRS Prospector 5.4 adicionado ao menu de aplicativos."
echo "Procure por: JRS Prospector 5.4"
