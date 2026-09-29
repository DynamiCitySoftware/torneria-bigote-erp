from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    odoo_url: str = "http://127.0.0.1:8074"
    odoo_db: str = "torneria_db"
    odoo_user: str = "admin"  # O el usuario de sistema que usemos

    #sensible
    odoo_password: str

    class Config:
        env_file = ".env"

settings = Settings()