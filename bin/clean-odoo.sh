#!/usr/bin/env bash
# Script para limpieza total de base de datos y archivos locales

# 1. Configurar variables por defecto si no vienen del entorno
DB_NAME="${DB_NAME:-torneria-db}"
# Basado en tu VS Code, tu carpeta de datos se llama .odoo_data u odoo_data
ODOO_DATA_DIR="${ODOO_DATA_DIR:-./.odoo_data}" 

echo "--- [CLEAN] Iniciando limpieza total ---"

# 2. Frenar temporalmente el servicio para liberar las conexiones de Postgres
# Si ejecutas Odoo mediante systemctl, descomenta las siguientes líneas:
echo "Deteniendo servicio Odoo..."
sudo systemctl stop odoo-torneria

echo "Borrando base de datos: $DB_NAME..."
# Añadimos -w para que espere a que termine el borrado antes de continuar
dropdb -h 127.0.0.1 -U postgres -w --if-exists "$DB_NAME"

# 3. Borrar el directorio de datos (filestore y sesiones)
if [ -d "$ODOO_DATA_DIR" ] && [ "$ODOO_DATA_DIR" != "/" ]; then
    echo "Eliminando directorio de datos: $ODOO_DATA_DIR..."
    rm -rf "$ODOO_DATA_DIR"
else
    echo "El directorio de datos $ODOO_DATA_DIR no existe o la ruta no es válida."
fi


echo "--- [CLEAN] Limpieza completada con éxito ---"