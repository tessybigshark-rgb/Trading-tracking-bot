from telegram import Update
from telegram.ext import ContextTypes, CommandHandler
from utils.pump import get_token_info
from config import SOLANA_RPC_URL

async def price(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: `/price <mint_address>`", parse_mode="Markdown")
        return

    mint = context.args[0].strip()
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    info = await get_token_info(mint)
    if not info:
        await update.message.reply_text(
            "❌ Failed to fetch data. Check the mint address or try again later."
        )
        return

    status = "✅ Graduated" if info["complete"] else f"📈 Curve Progress: {info['progress_pct']:.2f}%"
    text = (
        f"*Token:* `{mint}`\n"
        f"*Price:* {info['price_sol']:.9f} SOL\n"
        f"*Market Cap:* {info['market_cap_sol']:.2f} SOL\n"
        f"*Status:* {status}"
    )
    await update.message.reply_text(text, parse_mode="Markdown")

def register(app):
    app.add_handler(CommandHandler("price", price))
