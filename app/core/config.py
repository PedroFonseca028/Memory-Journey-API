from functools import lru_cache
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"


def _load_env_file() -> dict[str, str]:
    if not ENV_FILE.exists():
        return {}

    values: dict[str, str] = {}
    for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        value = value.split(" #", 1)[0].strip().strip('"').strip("'")
        values[key.strip()] = value

    return values


@lru_cache
def get_settings() -> dict[str, str]:
    env_values = _load_env_file()

    return {
        "database_url": os.getenv(
            "DATABASE_URL",
            env_values.get(
                "DATABASE_URL",
                os.getenv(
                    "NEON_DATABASE_URL",
                    env_values.get(
                        "NEON_DATABASE_URL",
                        "postgresql://postgres:pedro@localhost:5432/memory",
                    ),
                ),
            ),
        ),
        "mongo_database_url": os.getenv(
            "MONGO_DATABASE_URL",
            env_values.get("MONGO_DATABASE_URL", "mongodb://localhost:27017"),
        ),
        "mongo_database_name": os.getenv(
            "MONGO_DATABASE_NAME",
            env_values.get("MONGO_DATABASE_NAME", "memory_journey"),
        ),
    }
