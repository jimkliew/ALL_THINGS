import os
from pathlib import Path

import yaml

CONFIG_DIR = Path.home() / ".mat"
CONFIG_FILE = CONFIG_DIR / "config.yaml"
TOKEN_FILE = CONFIG_DIR / "token"

DEFAULT_CONFIG = {
    "api_url": "http://localhost:8000",
    "default_format": "table",
}


def ensure_config_dir():
    CONFIG_DIR.mkdir(exist_ok=True)


def load_config() -> dict:
    ensure_config_dir()
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            return {**DEFAULT_CONFIG, **yaml.safe_load(f)}
    return DEFAULT_CONFIG.copy()


def save_config(config: dict):
    ensure_config_dir()
    with open(CONFIG_FILE, "w") as f:
        yaml.dump(config, f)


def get_api_url() -> str:
    return os.environ.get("MAT_API_URL", load_config()["api_url"])


def save_token(token: str):
    ensure_config_dir()
    TOKEN_FILE.write_text(token)


def load_token() -> str | None:
    if TOKEN_FILE.exists():
        return TOKEN_FILE.read_text().strip()
    return None


def clear_token():
    if TOKEN_FILE.exists():
        TOKEN_FILE.unlink()
