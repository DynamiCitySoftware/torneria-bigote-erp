# tools/inspect_mails.py

def run(env):
    print(f"\n--- [INSPECCIÓN DE COLA DE CORREO] Base: {env.cr.dbname} ---")
    
    # 1. Conteo total y desglose por estado
    total_mails = env['mail.mail'].search_count([])
    print(f"Total de registros en mail.mail: {total_mails}")
    
    if total_mails == 0:
        print("La cola de correo está 100% vacía.")
        return

    states = env['mail.mail'].read_group([], ['state'], ['state'])
    print("\nDesglose por estado:")
    for s in states:
        print(f"  • Estado '{s['state']}': {s['state_count']} correos")

    # 2. Detalle de los últimos 5 correos (Read-Only)
    print("\nÚltimos 5 correos registrados:")
    mails = env['mail.mail'].search([], order='id desc', limit=5)
    
    for m in mails:
        print("-" * 60)
        print(f"ID: {m.id} | Estado: {m.state}")
        print(f"Para: {m.email_to}")
        print(f"Asunto: {m.subject}")
        if m.failure_reason:
            print(f"Motivo de Falla: {m.failure_reason}")
        else:
            print("Motivo de Falla: N/A (Sin errores registrados)")
    print("-" * 60 + "\n")