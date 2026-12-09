import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, TypeHandler, ApplicationHandlerStop
from config import TELEGRAM_BOT_TOKEN, ADMIN_USER_ID
from database import init_db
from handlers import start, price, track, alert  # Assume alert.py similar to price.py
from scheduler import check_alerts

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

# Simple sliding window rate limit (per user, 5 requests per minute)
USER_HITS = {}

def main() -> None:
    init_db()
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    # ... your handler registrations remain unchanged ...

    app.job_queue.run_repeating(check_alerts, interval=30, first=10)

    # Render deployment critical: use Webhook mode
    port = int(os.environ.get("PORT", 10000))  # Render will automatically inject PORT
    render_url = os.environ.get("RENDER_EXTERNAL_URL")  # Render automatically provides external URL
    
    if render_url:
        # Production environment (Render)
        webhook_url = f"{render_url}/webhook"
        logger.info(f"Starting webhook on port {port}, URL: {webhook_url}")
        app.run_webhook(
            listen="0.0.0.0",
            port=port,
            url_path="webhook",
            webhook_url=webhook_url,
            drop_pending_updates=True,
        )
    else:
        # Local development still uses polling
        logger.info("RENDER_EXTERNAL_URL not found, falling back to polling.")
        app.run_polling(allowed_updates=Update.ALL_TYPES)
        



async def rate_limiter(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.effective_user or not update.message or not update.message.text:
        return
    uid = update.effective_user.id
    now = time.time()
    hits = USER_HITS.get(uid, [])
    hits = [t for t in hits if now - t < 60]
    if len(hits) >= 5:
        await update.message.reply_text("⏳ Slow down! Max 5 commands per minute.")
        raise ApplicationHandlerStop
    hits.append(now)
    USER_HITS[uid] = hits

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error("Exception:", exc_info=context.error)
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text("⚠️ An internal error occurred.")

def main():
    init_db()
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    # Register rate limit as group -1 (highest priority)
    app.add_handler(TypeHandler(Update, rate_limiter), group=-1)
    app.add_error_handler(error_handler)

    start.register(app)
    price.register(app)
    track.register(app)
    alert.register(app)

    # Alert polling: every 30 seconds
    app.job_queue.run_repeating(check_alerts, interval=30, first=10)

    logger.info("Bot started.")
    app.run_polling()

if __name__ == "__main__":
    main()
