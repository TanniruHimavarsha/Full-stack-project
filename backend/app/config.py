import os
from pydantic import BaseModel


class Settings(BaseModel):
    secret_key: str
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    mongo_uri: str
    mongo_db_name: str = "multimodal_db"

    gemini_api_url: str
    gemini_api_key: str

    upload_folder: str = "uploads"
    allowed_extensions: list[str] = (
        "pdf,docx,pptx,txt,md,png,jpg,mp3,mp4".split(",")
    )

    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = True


def load_settings() -> Settings:
    # Load from environment variables. In dev, users may load via python-dotenv.
    return Settings(
        secret_key=os.environ.get("SECRET_KEY", "change-me"),
        algorithm=os.environ.get("ALGORITHM", "HS256"),
        access_token_expire_minutes=int(
            os.environ.get("ACCESS_TOKEN_EXPIRE_MINUTES", "60")
        ),
        mongo_uri=os.environ.get("MONGO_URI", "mongodb://localhost:27017"),
        mongo_db_name=os.environ.get("MONGO_DB_NAME", "multimodal_db"),
        gemini_api_url=os.environ.get("GEMINI_API_URL", ""),
        gemini_api_key=os.environ.get("GEMINI_API_KEY", ""),
        upload_folder=os.environ.get("UPLOAD_FOLDER", "uploads"),
        allowed_extensions=os.environ.get(
            "ALLOWED_EXTENSIONS", "pdf,docx,pptx,txt,md,png,jpg,mp3,mp4"
        ).split(","),
        host=os.environ.get("HOST", "0.0.0.0"),
        port=int(os.environ.get("PORT", "8000")),
        debug=os.environ.get("DEBUG", "True").lower() == "true",
    )


