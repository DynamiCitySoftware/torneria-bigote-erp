import base64
from odoo import http
from odoo.http import request
from odoo.addons.website.controllers.form import WebsiteForm

class TorneriaWebsiteForm(WebsiteForm):
    
    def insert_record(self, request, model, values, custom, meta=None):
        # 1. Dejamos que Odoo cree el registro de forma nativa. 
        # Esto nos devuelve el ID del nuevo crm.lead
        record_id = super().insert_record(request, model, values, custom, meta)
        
        # 2. Filtramos para actuar solo si el modelo destino es el CRM
        if model.model == 'crm.lead' and record_id:
            
            # 'adjuntos' será el nombre del atributo 'name' en nuestro <input> HTML de Fase 3
            if 'adjuntos' in request.httprequest.files:
                files = request.httprequest.files.getlist('adjuntos')
                
                for uploaded_file in files:
                    # Omitimos iteraciones vacías si el explorador mandó un form sin archivo
                    if not uploaded_file.filename:
                        continue
                        
                    # 3. Leemos el binario y lo codificamos en base64 (requisito de Odoo)
                    file_content = base64.b64encode(uploaded_file.read())
                    
                    # 4. Insertamos el attachment con sudo() saltando las restricciones del usuario público
                    request.env['ir.attachment'].sudo().create({
                        'name': uploaded_file.filename,
                        'type': 'binary',
                        'datas': file_content,
                        'res_model': 'crm.lead',
                        'res_id': record_id,
                    })
                    
        return record_id
