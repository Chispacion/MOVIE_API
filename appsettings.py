import os
from dotenv import load_dotenv

load_dotenv()

class AppSettings:
    TMDB_API_KEY = os.getenv("TMDB_API_KEY")
    TMDB_BASE_URL = os.getenv("TMDB_BASE_URL")

    LANGUAGE = "es-ES"
    TIMEOUT_SECONDS = 10
