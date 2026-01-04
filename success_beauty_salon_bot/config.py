import os
from pathlib import Path

PARSE_MODE = "Markdown"


def load_env() -> None:
    """
    Load .env from the project root (same level as .venv / README.md),
    even when running success_beauty_salon_bot/bot.py directly.
    """
    try:
        from dotenv import load_dotenv  # type: ignore
    except ModuleNotFoundError:
        return

    # project root = parent of the package folder
    project_root = Path(__file__).resolve().parent.parent
    env_path = project_root / ".env"

    # If .env exists, load it; otherwise load_dotenv() will just do nothing
    load_dotenv(dotenv_path=env_path, override=False)


def apply_proxy_from_env() -> None:
    http_proxy = (os.getenv("HTTP_PROXY") or "").strip()
    https_proxy = (os.getenv("HTTPS_PROXY") or "").strip()

    if http_proxy:
        os.environ["HTTP_PROXY"] = http_proxy
    if https_proxy:
        os.environ["HTTPS_PROXY"] = https_proxy


def get_token() -> str:
    token = (os.getenv("BOT_TOKEN") or "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN not found. Create a .env file with BOT_TOKEN=...")
    return token
