import logging
from odoo import models
from odoo.http import request

_logger = logging.getLogger(__name__)

class IrHttp(models.AbstractModel):
    _inherit = 'ir.http'

    @classmethod
    def _get_nearest_lang(cls, lang_code):
        # Llamamos al original para ver qué decide por defecto
        original_lang = super()._get_nearest_lang(lang_code)
        _logger.info(f"--- TORNERIA DEBUG: _get_nearest_lang recibido: {lang_code}, original calculado: {original_lang} ---")
        
        try:
            if request:
                website = request.env['website'].get_current_website()
                if website and website.default_lang_id:
                    forced_lang = website.default_lang_id.code
                    _logger.info(f"--- TORNERIA DEBUG: Forzando idioma del website: {forced_lang} ---")
                    return forced_lang
        except Exception as e:
            _logger.warning(f"--- TORNERIA DEBUG: Error al forzar idioma: {e} ---")

        return 'es_AR'