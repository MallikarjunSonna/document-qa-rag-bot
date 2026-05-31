from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    CHROMA_DB_DIR = "vector_store"

    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200

    TOP_K = 4

    EMBEDDING_MODEL = "text-embedding-3-small"

    LLM_MODEL = "gpt-4o-mini"


settings = Settings()