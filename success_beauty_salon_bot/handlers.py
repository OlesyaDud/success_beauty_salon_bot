import logging

from telegram import Update, ReplyKeyboardRemove
from telegram.error import BadRequest
from telegram.ext import ContextTypes

# ✅ Absolute imports so running bot.py directly works
from success_beauty_salon_bot.config import PARSE_MODE
from success_beauty_salon_bot.texts import (
    WELCOME_TEXT,
    LOCATION_TEXT,
    HOURS_TEXT,
    PAYMENTS_TEXT,
    FAQ_TEXT,
    WOMEN_CUT_TEXT,
    MEN_CUT_TEXT,
    COLORING_TEXT,
    BOOKING_TEXT,
)
from success_beauty_salon_bot.keyboards import (
    main_menu_kb,
    services_kb,
    back_to_menu_kb,
    quick_reply_kb,
    CB_SERVICES,
    CB_BOOK,
    CB_LOCATION,
    CB_FAQ,
    CB_HOURS,
    CB_PAYMENTS,
    CB_CLOSE,
    CB_BACK_TO_MENU,
    CB_WOMEN_CUT,
    CB_MEN_CUT,
    CB_COLORING,
)

logger = logging.getLogger(__name__)


async def edit_or_send(query, text: str, reply_markup=None, parse_mode=PARSE_MODE) -> None:
    """
    Try to edit the inline message; if Telegram can't edit it, send a new message.
    This makes inline buttons feel reliable across Telegram clients.
    """
    try:
        await query.edit_message_text(text=text, reply_markup=reply_markup, parse_mode=parse_mode)
    except BadRequest as e:
        logger.warning("edit_message_text failed (%s). Falling back to sending new message.", e)
        if query.message:
            await query.message.reply_text(text, reply_markup=reply_markup, parse_mode=parse_mode)
    except Exception as e:
        logger.exception("Unexpected error in edit_or_send: %s", e)
        if query.message:
            await query.message.reply_text(text, reply_markup=reply_markup, parse_mode=parse_mode)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user = update.effective_user
    if not update.message:
        return

    await update.message.reply_text(
        f"Hi, {user.first_name}!\n\n{WELCOME_TEXT}",
        parse_mode=PARSE_MODE,
        reply_markup=quick_reply_kb(),
    )
    await update.message.reply_text("Main menu:", reply_markup=main_menu_kb())


async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    if not query:
        return

    await query.answer()
    data = query.data or ""
    logger.info("INLINE CLICK: %s", data)

    if data == CB_SERVICES:
        # no markdown here, simple text
        await edit_or_send(query, "💇‍♀️ Please select a service:", reply_markup=services_kb(), parse_mode=None)

    elif data == CB_WOMEN_CUT:
        await edit_or_send(query, WOMEN_CUT_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_MEN_CUT:
        await edit_or_send(query, MEN_CUT_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_COLORING:
        await edit_or_send(query, COLORING_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_LOCATION:
        await edit_or_send(query, LOCATION_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_HOURS:
        await edit_or_send(query, HOURS_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_PAYMENTS:
        await edit_or_send(query, PAYMENTS_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_FAQ:
        await edit_or_send(query, FAQ_TEXT, reply_markup=back_to_menu_kb())

    elif data == CB_BOOK:
        await edit_or_send(query, BOOKING_TEXT, reply_markup=back_to_menu_kb(), parse_mode=None)

    elif data == CB_BACK_TO_MENU:
        await edit_or_send(query, "Please choose an option:", reply_markup=main_menu_kb(), parse_mode=None)

    elif data == CB_CLOSE:
        try:
            await query.delete_message()
        except Exception as e:
            logger.warning("delete_message failed: %s", e)

    else:
        await edit_or_send(query, "Unknown action. Returning to menu.", reply_markup=main_menu_kb(), parse_mode=None)


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return

    text = (update.message.text or "").strip().lower()
    logger.info("TEXT: %s", text)

    if text == "book":
        await update.message.reply_text(BOOKING_TEXT, reply_markup=main_menu_kb())

    elif text == "services":
        await update.message.reply_text("💇‍♀️ Please select a service:", reply_markup=services_kb())

    elif text == "location":
        await update.message.reply_text(LOCATION_TEXT, parse_mode=PARSE_MODE, reply_markup=back_to_menu_kb())

    elif text == "hours":
        await update.message.reply_text(HOURS_TEXT, parse_mode=PARSE_MODE, reply_markup=back_to_menu_kb())

    elif text == "faq":
        await update.message.reply_text(FAQ_TEXT, parse_mode=PARSE_MODE, reply_markup=back_to_menu_kb())

    elif text == "hide keyboard":
        await update.message.reply_text("Okay — hiding the quick buttons.", reply_markup=ReplyKeyboardRemove())

    else:
        await update.message.reply_text("I didn’t understand. Type /start or use the buttons.")


async def on_error(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.exception("ERROR while handling update", exc_info=context.error)
