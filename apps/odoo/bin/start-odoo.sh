#!/usr/bin/env bash
# Arranque del servidor Odoo para desarrollo de Torneria-ERP

echo "--- [START] Iniciando servidor Odoo (Torneria) ---"
echo "Base de datos: $DB_NAME"
echo "Addons: $ODOO_ADDONS_PATH"

odoo server -d "$DB_NAME" \
  --db_host=127.0.0.1 \
  --xmlrpc-interface=0.0.0.0 \
  --xmlrpc-port=$ODOO_PORT \
  --addons-path="$ODOO_ADDONS_PATH" \
  --data-dir="$ODOO_DATA_DIR" \
  --proxy-mode \
  --no-database-list \


 # --proxy-mode imprescindible para que Odoo acepte las cabeceras X-Forwarded-For que envía Cloudflare
 # no-database-list quita el listado de bases de datos en el login