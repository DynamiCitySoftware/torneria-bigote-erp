import httpx
from app.config import settings

class OdooClient:
    def __init__(self):
        self.url = f"{settings.odoo_url}/jsonrpc"
        self.db = settings.odoo_db
        self.user = settings.odoo_user
        self.password = settings.odoo_password

    async def _json_rpc(self, service: str, method: str, args: list):
        payload = {
            "jsonrpc": "2.0",
            "method": "call",
            "params": {
                "service": service,
                "method": method,
                "args": args
            },
            "id": 1
        }
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(self.url, json=payload)
            response.raise_for_status()
            res_json = response.json()
            if "error" in res_json:
                raise Exception(f"Error de Odoo JSON-RPC: {res_json['error']}")
            return res_json["result"]

    async def authenticate(self) -> int:
        """Autentica contra la DB de Odoo y retorna el UID del usuario."""
        return await self._json_rpc("common", "authenticate", [self.db, self.user, self.password, {}])

    async def create_lead(self, name: str, contact_name: str, phone: str, description: str, channel: str) -> int:
        """Crea una oportunidad en crm.lead y retorna su ID."""
        uid = await self.authenticate()
        
        lead_data = {
            "name": f"Consulta: {name} ({channel})",
            "partner_name": contact_name,
            "mobile": phone,
            "description": description,
            "user_id": False, # Queda asignado al equipo, sin un usuario vendedor específico de entrada
        }

        lead_id = await self._json_rpc(
            "object", 
            "execute_kw", 
            [self.db, uid, self.password, "crm.lead", "create", [lead_data]]
        )
        return lead_id

odoo_client = OdooClient()