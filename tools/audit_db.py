# tools/audit_db.py
import odoo

def run(env):
    print(f"--- Base de datos activa: {env.cr.dbname} ---")
    
    # Estado de los correos
    states = env['mail.mail'].read_group([], ['state'], ['state'])
    print("Distribución actual:")
    for s in states:
        print(f" - Estado '{s['state']}': {s['state_count']} correos")

def reset_exceptions(env):
    # Buscamos los correos en estado exception
    failed_mails = env['mail.mail'].search([('state', '=', 'exception')])
    count = len(failed_mails)
    print(f"Encontrados {count} correos en estado 'exception'. Reseteándolos a 'outgoing'...")
    
    # Los pasamos a 'outgoing' y limpiamos el error para que el cron/mock los procese de nuevo
    failed_mails.write({
        'state': 'outgoing',
        'failure_reason': False
    })
    env.cr.commit()
    print("¡Correos reseteados con éxito a la cola de salida!")