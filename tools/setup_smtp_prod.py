# tools/setup_smtp_prod.py
import os

def run(env):
    print("--- Configurando servidor SMTP saliente ---")
    
    # Leemos credenciales desde variables de entorno (para no hardcodear secretos)
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER", "")
    smtp_pass = os.getenv("SMTP_PASS", "")
    smtp_encryption = os.getenv("SMTP_ENCRYPTION", "starttls") # 'starttls' o 'ssl'

    MailServer = env['ir.mail_server']
    
    # Buscamos si ya existe la configuración primaria
    existing = MailServer.search([('name', '=', 'Primary_SMTP')], limit=1)
    
    vals = {
        'name': 'Primary_SMTP',
        'smtp_host': smtp_host,
        'smtp_port': smtp_port,
        'smtp_user': smtp_user,
        'smtp_pass': smtp_pass,
        'smtp_encryption': smtp_encryption,
        'sequence': 10,
    }
    
    if existing:
        existing.write(vals)
        print(f"valores: {vals}")
        print("Servidor SMTP actualizado.")
    else:
        MailServer.create(vals)
        print("Servidor SMTP creado exitosamente.")
        
    env.cr.commit()