#!/usr/bin/env python3
import sys
import os
import argparse

# Aseguramos que la raíz esté en el path
sys.path.append(os.getcwd())

# Parseamos argumentos para saber qué herramienta correr
parser = argparse.ArgumentParser(description="Ejecutor de herramientas de mantenimiento para Tornería ERP")
parser.add_argument('tool', type=str, help="Nombre del módulo dentro de tools (ej: purge_mails)")
args = parser.parse_args()

print(f"--- [TORNERÍA INFRA] Inicializando entorno para herramienta: {args.tool} ---")

# Simulamos el arranque del entorno Odoo para inyectarlo al script
import odoo
from odoo.tools.config import config

# Forzamos los parámetros básicos de conexión a la base de datos de desarrollo
config['db_name'] = 'torneria_db'
config['db_host'] = '127.0.0.1'

# Abrimos una conexión directa a la base de datos usando la API de Odoo
db = odoo.sql_db.db_connect(config['db_name'])
with db.cursor() as cr:
    env = odoo.api.Environment(cr, odoo.SUPERUSER_ID, {})
    
    # Importamos dinámicamente la herramienta solicitada
    try:
        tool_module = __import__(f"tools.{args.tool}", fromlist=['run'])
        if hasattr(tool_module, 'run'):
            tool_module.run(env)
        else:
            print(f"Error: El módulo 'tools.{args.tool}' no contiene una función 'run(env)'.")
    except Exception as e:
        print(f"Error al ejecutar la herramienta: {e}")
        raise e