import sqlite3
from telegram import Update
from telegram.ext import ContextTypes, CommandHandler
from database import get_db


async def track(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: `/track <mint_address>`", parse_mode="Markdown")
        return
    mint = context.args[0].strip()
    uid = update.effective_user.id
    with get_db() as conn:
        try:
            conn.execute("INSERT INTO watchlist (user_id, mint) VALUES (?, ?)", (uid, mint))
            await update.message.reply_text(f"✅ Added `{mint}` to your watchlist.", parse_mode="Markdown")
        except sqlite3.IntegrityError:
            await update.message.reply_text("Already in your watchlist.")

async def list_tokens(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    with get_db() as conn:
        rows = conn.execute("SELECT mint FROM watchlist WHERE user_id = ?", (uid,)).fetchall()
    if not rows:
        await update.message.reply_text("Your watchlist is empty.")
        return
    text = "*Your Watchlist:*\n" + "\n".join(f"• `{r['mint']}`" for r in rows)
    await update.message.reply_text(text, parse_mode="Markdown")

def register(app):
    app.add_handler(CommandHandler("track", track))
    app.add_handler(CommandHandler("list", list_tokens))
