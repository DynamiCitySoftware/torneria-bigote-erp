# apps/wapp-bot/app/main.py
import httpx
from fastapi import FastAPI, Request, Response, HTTPException
from pydantic_settings import BaseSettings, SettingsConfigDict
from app.utils import normalizar_telefono_argentino  # 👈 Importamos la utilidad

class Settings(BaseSettings):
    verify_token: str = "token_de_torneria_seguro"
    whatsapp_token: str = ""
    phone_number_id: str = "1412854611903772"
    whatsapp_api_url: str = "https://graph.facebook.com/v19.0"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()
app = FastAPI(title="Tornería WhatsApp Bot")

@app.get("/webhook")
async def verify_webhook(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode and token:
        if mode == "subscribe" and token == settings.verify_token:
            return Response(content=challenge, media_type="text/plain", status_code=200)
        else:
            raise HTTPException(status_code=403, detail="Token inválido")
    raise HTTPException(status_code=400, detail="Parámetros faltantes")

@app.post("/webhook")
async def receive_whatsapp_message(request: Request):
    try:
        body = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Payload JSON inválido")

    print("--- WEBHOOK RECIBIDO ---")

    try:
        entry = body.get("entry", [])[0]
        changes = entry.get("changes", [])[0]
        value = changes.get("value", {})
        messages = value.get("messages", [])

        if messages:
            msg = messages[0]
            remitente_crudo = msg.get("from")
            
            # Normalizamos el teléfono aplicando nuestra función en español
            remitente_normalizado = normalizar_telefono_argentino(remitente_crudo)
            
            msg_body = msg.get("text", {}).get("body", "")
            
            print(f"Mensaje de {remitente_normalizado} (crudo: {remitente_crudo}): '{msg_body}'")

            # Respondemos usando el número normalizado
            await enviar_respuesta_whatsapp(remitente_normalizado)

    except Exception as e:
        print(f"Error procesando el payload: {e}")

    return {"status": "ok"}

async def enviar_respuesta_whatsapp(telefono_destino: str):
    url = f"{settings.whatsapp_api_url}/{settings.phone_number_id}/messages"
    headers = {
        "Authorization": f"Bearer {settings.whatsapp_token}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": telefono_destino,
        "type": "text",
        "text": {
            "body": "hola, ¿en qué puedo ayudarte crack?"
        }
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=payload, headers=headers)
        print(f"Respuesta enviada a Meta. Status: {response.status_code} | Body: {response.text}")