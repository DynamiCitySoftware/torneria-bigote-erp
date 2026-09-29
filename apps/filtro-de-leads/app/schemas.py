from pydantic import BaseModel, Field
from typing import Optional

class LeadInbound(BaseModel):
    sheet_row_id: int = Field(..., description="Fila del Google Sheet para callback")
    nombre_contacto: str
    telefono: Optional[str] = None
    canal_origen: str = "redes_sociales" # instagram, facebook, whatsapp
    mensaje: str
    
class LeadResponse(BaseModel):
    status: str
    odoo_lead_id: int
    message: str