#!/usr/bin/env bash
set -e

# Validar que se haya pasado al menos un argumento
if [ -z "$1" ]; then
    echo "❌ Error: Debes especificar el nombre del tool a ejecutar (ej: run-tool purge_mails)"
    echo "Tools disponibles en ./tools/:"
    if [ -d "./tools" ]; then
        ls -1 ./tools/*.py 2>/dev/null | xargs -n1 basename | sed 's/\.py$//' | grep -v '^__' | sed 's/^/  - /'
    fi
    exit 1
fi

TOOL_NAME="$1"
DB_NAME="${DB_NAME:-torneria_db}"

echo "--- [TORNERÍA INFRA] Ejecutando tool '$TOOL_NAME' en base '$DB_NAME' ---"

# Invocamos odoo shell inyectando la inicialización del sys.path y la ejecución del módulo
odoo shell -d "$DB_NAME" \
  --db_host=127.0.0.1 \
  --addons-path="$ODOO_ADDONS_PATH" \
  --data-dir="$ODOO_DATA_DIR" <<EOF
import sys, os
sys.path.append(os.getcwd())

try:
    import tools.${TOOL_NAME} as tool
    if hasattr(tool, 'run'):
        tool.run(env)
    else:
        print("❌ Error: El módulo 'tools.${TOOL_NAME}' no define una función 'run(env)'.")
except ModuleNotFoundError as e:
    print(f"❌ Error: No se encontró el script 'tools/${TOOL_NAME}.py' (o sus dependencias): {e}")
except Exception as e:
    print(f"❌ Error durante la ejecución del tool '${TOOL_NAME}': {e}")
    raise e
EOF

echo "--- [TORNERÍA INFRA] Proceso finalizado ---"