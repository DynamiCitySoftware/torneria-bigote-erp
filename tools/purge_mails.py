# tools/purge_mails.py
import odoo

def run(env):
    print(f"--- Base de datos activa: {env.cr.dbname} ---")
    
    # Buscamos absolutamente todos los correos de la tabla mail.mail
    mails = env['mail.mail'].search([])
    total_count = len(mails)
    
    if total_count == 0:
        print("La cola de correos ya está completamente vacía.")
        return

    print(f"Se encontraron {total_count} correos en la cola. Procediendo a la purga total...")
    
    # Eliminamos los registros de un golpe
    mails.unlink()
    env.cr.commit()
    
    print("¡Cola de correos purgada con éxito! La tabla mail.mail está a 0.")