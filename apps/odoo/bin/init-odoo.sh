#!/usr/bin/env bash
# Inicialización de Odoo 18 para el Torneria Bigote

echo "--- [INIT] Instalando Odoo 18 (Base) ---"

# Intenta crear la base de datos si no existe
createdb -h 127.0.0.1 -U postgres "$DB_NAME" || echo "La base de datos ya existe o se creó previamente."

#1 Ejecuta el servidor solo para instalar el módulo base y se detiene
odoo server -d "$DB_NAME" \
  -i base \
  --db_host=127.0.0.1 \
  --xmlrpc-interface=0.0.0.0 \
  --addons-path="$ODOO_ADDONS_PATH" \
  --data-dir="$ODOO_DATA_DIR" \
  --without-demo=all \
  --stop-after-init

#2 Se agregan las traducciones a español
odoo server -d "$DB_NAME" \
  --db_host=127.0.0.1 \
  --addons-path="$ODOO_ADDONS_PATH" \
  --data-dir="$ODOO_DATA_DIR" \
  --load-language=es_AR \
  --stop-after-init

#3 Se cargan los modulos elegidos (falta modulo custom)
odoo server -d "$DB_NAME" \
  -i contacts,project,crm,mrp,stock,website,sale_management,base_automation,account,maintenance,torneria_core \
  --db_host=127.0.0.1 \
  --xmlrpc-interface=0.0.0.0 \
  --addons-path="$ODOO_ADDONS_PATH" \
  --data-dir="$ODOO_DATA_DIR" \
  --without-demo=all \
  --stop-after-init

echo "-------------------------------------------------------"
echo "--- INICIALIZACIÓN BÁSICA COMPLETA ---"
echo "-------------------------------------------------------"