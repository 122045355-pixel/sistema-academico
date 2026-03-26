from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "Sistema Académico API"
    app_version: str = "1.0.0"
    
    # URL para SQLite (creará el archivo academico.db)
    database_url: str = "sqlite:///./academico.db"

    class Config:
        env_file = ".env"

# Instancia global
settings = Settings()