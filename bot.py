from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

TOKEN = "8953295932:AAHnS1cb3zq6DjXQZ57u2r5ADey7XDOQojE"

MENU_URL = "https://s47437829-creator.github.io/oltin-tepa--menu/"

waiting_for_review = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🍽 Меню", url=MENU_URL)],
        [InlineKeyboardButton("⭐ Оставить отзыв", callback_data="review")]
    ]

    await update.message.reply_text(
        "Добро пожаловать в Oltin Tepa Restaurant!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "review":
        waiting_for_review.add(query.from_user.id)
        await query.message.reply_text(
            "Напишите ваш отзыв одним сообщением."
        )

async def review(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id

    if user_id in waiting_for_review:
        waiting_for_review.remove(user_id)

        await update.message.reply_text(
            "Спасибо! Ваш отзыв получен."
        )

        print(
            f"Новый отзыв от @{update.message.from_user.username}: "
            f"{update.message.text}"
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, review))

app.run_polling()