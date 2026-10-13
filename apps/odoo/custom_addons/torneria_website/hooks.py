import logging
from odoo import api, SUPERUSER_ID

_logger = logging.getLogger(__name__)

def setup_default_language(cr, registry):
    _logger.info("==================================================")
    _logger.info("--- TORNERIA HOOK: Ejecutando setup_default_language ---")
    _logger.info("==================================================")
    
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    # Buscamos por código, inmune a IDs externos
    lang_es = env['res.lang'].search([('code', '=', 'es_AR')], limit=1)
    lang_en = env['res.lang'].search([('code', '=', 'en_US')], limit=1)
    
    if lang_es:
        lang_es.write({'sequence': 1, 'active': True})
        _logger.info("--- TORNERIA HOOK: es_AR seteado a secuencia 1 ---")
    else:
        _logger.warning("--- TORNERIA HOOK: No se encontró el idioma es_AR en res.lang ---")
        
    if lang_en:
        lang_en.write({'sequence': 10, 'active': True})
        _logger.info("--- TORNERIA HOOK: en_US seteado a secuencia 10 ---")
        
    # Forzamos el idioma por defecto en el website principal
    website = env['website'].browse(1)
    if website and lang_es:
        website.write({'default_lang_id': lang_es.id})
        _logger.info(f"--- TORNERIA HOOK: Website default_lang_id actualizado a ID {lang_es.id} ---")
    
    env.cr.commit()
    _logger.info("--- TORNERIA HOOK: Finalizado con éxito ---")