import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


ENV_PATH = Path(__file__).resolve().parents[2] / ".env"

load_dotenv(ENV_PATH)

MODEL_NAME = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)


@lru_cache
def get_groq_client() -> Groq:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured"
        )

    return Groq(
        api_key=api_key,
        timeout=20.0,
        max_retries=1
    )