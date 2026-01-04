import logging

from telegram import Update
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)

# ✅ Absolute imports so running bot.py directly works
from success_beauty_salon_bot.config import load_env, apply_proxy_from_env, get_token
from success_beauty_salon_bot.handlers import start, button_click, handle_text, on_error

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main() -> None:
    load_env()
    apply_proxy_from_env()
    token = get_token()

    app: Application = ApplicationBuilder().token(token).build()

    # Inline buttons
    app.add_handler(CallbackQueryHandler(button_click))

    # Commands + text messages (reply keyboard)
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    # Error handler
    app.add_error_handler(on_error)

    print("Bot started. Press Ctrl+C to stop.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
