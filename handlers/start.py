from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ContextTypes,
    CommandHandler,          # ← must be here
    CallbackQueryHandler,
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 Check Price", callback_data="menu_price"),
         InlineKeyboardButton("👀 My Watchlist", callback_data="menu_list")],
        [InlineKeyboardButton("🔔 Set Alert", callback_data="menu_alert"),
         InlineKeyboardButton("❓ Help", callback_data="menu_help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Welcome to Pump.fun Tracker!\nChoose an option:",
        reply_markup=reply_markup
    )

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "menu_price":
        await query.edit_message_text("Please send: `/price <mint_address>`", parse_mode="Markdown")
    elif query.data == "menu_list":
        await query.edit_message_text("Please send: `/list`")
    elif query.data == "menu_alert":
        await query.edit_message_text("Please send: `/alert <mint> <above|below> <price>`")
    elif query.data == "menu_help":
        await query.edit_message_text("Use /help to see full command guide.")

def register(app):
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_callback, pattern="^menu_"))
