import logging
from telegram.ext import ContextTypes
from database import get_db
from utils.pump import get_token_info

logger = logging.getLogger(__name__)

async def check_alerts(context: ContextTypes.DEFAULT_TYPE):
    """Check all active alerts every 30 seconds"""
    with get_db() as conn:
        alerts = conn.execute(
            "SELECT id, user_id, mint, direction, target_price FROM alerts WHERE is_active = 1"
        ).fetchall()

    for a in alerts:
        info = await get_token_info(a["mint"])
        if not info:
            continue
        current = info["price_sol"]
        triggered = (
            (a["direction"] == "above" and current >= a["target_price"]) or
            (a["direction"] == "below" and current <= a["target_price"])
        )
        if triggered:
            try:
                await context.bot.send_message(
                    chat_id=a["user_id"],
                    text=(
                        f"🚨 *Alert Triggered!*\n"
                        f"Token: `{a['mint']}`\n"
                        f"Condition: {a['direction']} {a['target_price']:.9f} SOL\n"
                        f"Current: {current:.9f} SOL"
                    ),
                    parse_mode="Markdown"
                )
                with get_db() as conn:
                    conn.execute("UPDATE alerts SET is_active = 0 WHERE id = ?", (a["id"],))
            except Exception as e:
                logger.error(f"Failed to send alert {a['id']}: {e}")
