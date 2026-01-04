from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
    KeyboardButton,
)

# ----------------------------
# Callback Data Constants
# ----------------------------
CB_SERVICES = "services"
CB_BOOK = "book"
CB_LOCATION = "location"
CB_FAQ = "faq"
CB_HOURS = "hours"
CB_PAYMENTS = "payments"
CB_CLOSE = "close"
CB_BACK_TO_MENU = "back_to_menu"

CB_WOMEN_CUT = "women_cut"
CB_MEN_CUT = "men_cut"
CB_COLORING = "coloring"


# ----------------------------
# Inline Keyboards
# ----------------------------
def main_menu_kb() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("💇‍♀️ Services & Prices", callback_data=CB_SERVICES)],
        [InlineKeyboardButton("📅 Book Appointment", callback_data=CB_BOOK)],
        [
            InlineKeyboardButton("📍 Location", callback_data=CB_LOCATION),
            InlineKeyboardButton("❓ FAQ", callback_data=CB_FAQ),
        ],
        [
            InlineKeyboardButton("⏰ Working Hours", callback_data=CB_HOURS),
            InlineKeyboardButton("💳 Payments", callback_data=CB_PAYMENTS),
        ],
        [InlineKeyboardButton("❌ Close", callback_data=CB_CLOSE)],
    ]
    return InlineKeyboardMarkup(keyboard)


def services_kb() -> InlineKeyboardMarkup:
    keyboard = [
        [InlineKeyboardButton("💇‍♀️ Women’s Haircut", callback_data=CB_WOMEN_CUT)],
        [InlineKeyboardButton("💇‍♂️ Men’s Haircut", callback_data=CB_MEN_CUT)],
        [InlineKeyboardButton("🎨 Hair Coloring", callback_data=CB_COLORING)],
        [InlineKeyboardButton("⬅️ Back to Menu", callback_data=CB_BACK_TO_MENU)],
    ]
    return InlineKeyboardMarkup(keyboard)


def back_to_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("⬅️ Back to Menu", callback_data=CB_BACK_TO_MENU)]]
    )


# ----------------------------
# Reply Keyboard (bottom buttons)
# ----------------------------
def quick_reply_kb() -> ReplyKeyboardMarkup:
    keyboard = [
        [KeyboardButton("Services"), KeyboardButton("Book")],
        [KeyboardButton("Location"), KeyboardButton("FAQ")],
        [KeyboardButton("Hours"), KeyboardButton("Hide keyboard")],
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
