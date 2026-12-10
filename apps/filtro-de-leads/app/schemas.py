# Ruta: apps/filtro-de-leads/app/schemas.py en PC SV - reemplazar TODO el archivo
from pydantic import BaseModel, Field
from typing import Optional

class LeadInbound(BaseModel):
    sheet_row_id: int = Field(..., description="Fila del Google Sheet para callback")
    nombre_contacto: str
    telefono: Optional[str] = None
    canal_origen: str = "redes_sociales" # instagram, facebook, whatsapp
    mensaje: str
    # VALOR GENERICO cantidad: ej 10 para engranaje-01. Es Optional para no romper leads viejos sin cantidad.
    cantidad: Optional[int] = None
    # VALOR GENERICO link_plano: ej "https://drive.google.com/file/d/ABC123/view". Acepta cualquier link, PDF o DXF. La extensión la valida diseño al crear la MO.
    link_plano: Optional[str] = None


class LeadResponse(BaseModel):
    status: str
    odoo_lead_id: int
    message: str