# Ruta: apps/filtro-de-leads/app/services/odoo_client.py en PC SV - reemplazar TODO el archivo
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
        """Autentia contra la DB de Odoo y retorna el UID del usuario."""
        return await self._json_rpc("common", "authenticate", [self.db, self.user, self.password, {}])

    async def create_lead(self, name: str, contact_name: str, phone: str, description: str, channel: str, cantidad: int | None = None, link_plano: str | None = None) -> int:
        """Crea una oportunidad en crm.lead y retorna su ID."""
        uid = await self.authenticate()

        # Se guarda cantidad y link en description para no exigir módulo custom.
        # VALOR GENERICO link_plano: ej link de Drive con PDF o DXF.
        lineas_extra = []
        if cantidad is not None:
            lineas_extra.append(f"Cantidad: {cantidad}")
        if link_plano:
            lineas_extra.append(f"Plano: {link_plano.strip()}")
        descripcion_full = description
        if lineas_extra:
            descripcion_full = descripcion_full + "\n" + "\n".join(lineas_extra)

        lead_data = {
            "name": f"Consulta: {name} ({channel})",
            "partner_name": contact_name,
            "mobile": phone,
            "description": descripcion_full,
            "user_id": False, # Queda asignado al equipo, sin un usuario vendedor específico de entrada
        }

        lead_id = await self._json_rpc(
            "object", 
            "execute_kw", 
            [self.db, uid, self.password, "crm.lead", "create", [lead_data]]
        )
        return lead_id

odoo_client = OdooClient()