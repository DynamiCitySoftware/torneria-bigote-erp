{
    'name': 'Tornería - Website a CRM',
    'version': '18.0.1.0.0',
    'category': 'Website/Website',
    'summary': 'Extiende el formulario de contacto web para adjuntar planos y vincularlos al Lead',
    'author': 'Tornería Bigote',
    'depends': [
        'base', 'website', 'crm', 'website_crm' # Dependencia estricta: asegura que el módulo nativo se instale primero
    ],
    'data': [
        # Acá inyectaremos las vistas XML en la Fase 3.
        'views/contact_templates.xml', 
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}