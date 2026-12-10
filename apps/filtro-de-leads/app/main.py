# Ruta: apps/filtro-de-leads/app/main.py en PC SV - reemplazar TODO el archivo
import re
from fastapi import FastAPI, HTTPException
from app.schemas import LeadInbound, LeadResponse
from app.services.odoo_client import odoo_client

app = FastAPI(title="Filtro de Leads - Tornería Bigote")

def sanitize_phone(phone_str: str) -> str:
    """Limpia caracteres extraños del teléfono y fuerza formato numérico básico."""
    if not phone_str:
        return ""
    # Mantiene solo números y el símbolo '+'
    cleaned = re.sub(r"[^\d+]", "", phone_str)
    # Si empieza con 11 o 15 (formato local común en Argentina), se puede normalizar
    if cleaned.startswith("11") and len(cleaned) == 10:
        cleaned = "+549" + cleaned
    elif cleaned.startswith("15") and len(cleaned) == 10:
        cleaned = "+54911" + cleaned[2:]
    return cleaned

@app.get("/")
def health_check():
    return {"status": "ok", "service": "filtro-de-leads"}

@app.post("/v1/leads", response_model=LeadResponse)
async def receive_lead(lead: LeadInbound):
    try:
        # 1. Sanitización de datos
        phone_clean = sanitize_phone(lead.telefono)

        # 2. Inyección directa a Odoo CRM via JSON-RPC
        odoo_id = await odoo_client.create_lead(
            name=lead.nombre_contacto,
            contact_name=lead.nombre_contacto,
            phone=phone_clean,
            description=f"Origen: {lead.canal_origen}\nDetalle: {lead.mensaje}",
            channel=lead.canal_origen,
            cantidad=lead.cantidad,
            link_plano=lead.link_plano
        )

        return LeadResponse(
            status="success",
            odoo_lead_id=odoo_id,
            message="Lead creado exitosamente en Odoo CRM"
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error procesando el lead: {str(e)}")