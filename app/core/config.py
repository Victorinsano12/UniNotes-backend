from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str = "mysql+pymysql://root:@localhost:3306/uninotes"
    jwt_secret: str = "cambia-esta-clave-por-una-larga-y-secreta"
    jwt_expira_minutos: int = 60 * 24
    uploads_dir: str = "uploads"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
