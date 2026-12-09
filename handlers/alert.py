from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ContextTypes,
    CommandHandler,
    CallbackQueryHandler,
)


async def alert(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if len(context.args) < 3:
        await update.message.reply_text(
            "Usage: `/alert <mint> <above|below> <price>`\n"
            "Example: `/alert 7xKX...abc above 0.0000002`",
            parse_mode="Markdown",
        )
        return

    mint, direction, raw_price = context.args[0], context.args[1].lower(), context.args[2]

    if direction not in ("above", "below"):
        await update.message.reply_text(
            "Direction must be `above` or `below`.", parse_mode="Markdown"
        )
        return

    try:
        target = float(raw_price)
        if target <= 0:
            raise ValueError
    except ValueError:
        await update.message.reply_text("Price must be a positive number.")
        return

    with get_db() as conn:
        conn.execute(
            "INSERT INTO alerts (user_id, mint, direction, target_price) "
            "VALUES (?, ?, ?, ?)",
            (update.effective_user.id, mint, direction, target),
        )

    await update.message.reply_text(
        f"🔔 Alert set: notify when `{mint}` goes *{direction}* {target:.9f} SOL.",
        parse_mode="Markdown",
    )


def register(app) -> None:
    app.add_handler(CommandHandler("alert", alert))
