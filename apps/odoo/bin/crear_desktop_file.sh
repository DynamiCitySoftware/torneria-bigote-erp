#!/usr/bin/env bash
# Script optimizado: El servicio Systemd maneja el backend, 
# este .desktop solo abre la UI en el navegador.

PRJ_ROOT="$(pwd)"
DESKTOP_DIR="$HOME/.local/share/applications"
DESKTOP_FILE="$DESKTOP_DIR/torneria-odoo.desktop"

# Aseguramos que la carpeta de aplicaciones del usuario existe
mkdir -p "$DESKTOP_DIR"

echo "--- [CONFIG] Generando acceso directo web en $DESKTOP_FILE ---"

# Responsabilidad única: Mandar a Firefox directamente al puerto del servicio
LAUNCH_CMD="firefox http://localhost:8071"

cat <<EOF > "$DESKTOP_FILE"
[Desktop Entry]
Name=Odoo Torneria ($(basename "$PRJ_ROOT"))
Comment=Abrir interfaz web de Odoo 18 (Colegio de Arquitectos)
Exec=$LAUNCH_CMD
Icon=$PRJ_ROOT/img/odoo.png
Terminal=false
Type=Application
Categories=Development;
EOF

chmod +x "$DESKTOP_FILE"
echo "--- [OK] Acceso directo listo en tu menú de aplicaciones ---"