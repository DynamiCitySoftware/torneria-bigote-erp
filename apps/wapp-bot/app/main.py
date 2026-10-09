from fastapi import FastAPI, Request, Query, HTTPException
from app.config import settings
import httpx

app = FastAPI(title="WhatsApp Bot - Tornería")

@app.get("/webhook")
async def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_verify_token: str = Query(None, alias="hub.verify_token"),
    hub_challenge: str = Query(None, alias="hub.challenge")
):
    """Endpoint requerido por Meta para validar la propiedad del Webhook."""
    if hub_mode == "subscribe" and hub_verify_token == settings.verify_token:
        return int(hub_challenge)
    raise HTTPException(status_code=403, detail="Token de verificación inválido")

@app.post("/webhook")
async def receive_message(request: Request):
    """Recibe los mensajes de los clientes y dispara la respuesta."""
    payload = await request.json()
    
    # Lógica stateless de parseo
    # 1. Extraer el número del remitente del JSON de Meta
    # 2. Si es un mensaje de texto válido:
    # 3. Disparar función asíncrona httpx.post() hacia graph.facebook.com respondiendo con el link.
    
    # Meta exige que siempre respondas 200 OK rápido, o reintentará el envío.
    return {"status": "ok"}