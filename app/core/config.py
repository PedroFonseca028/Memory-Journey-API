from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    NEON_DATABASE_URL: str

    CLOUDINARY_URL: str

    MONGO_DATABASE_URL: str
    MONGO_DATABASE_NAME: str

    NEO4J_URI: str
    NEO4J_USERNAME: str
    NEO4J_PASSWORD: str
    NEO4J_DATABASE: str = "neo4j"

    AURA_INSTANCEID: str | None = None
    AURA_INSTANCENAME: str | None = None

    class Config:
        env_file = ".env"


settings = Settings()
