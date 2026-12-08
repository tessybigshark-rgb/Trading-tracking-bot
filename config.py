import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("9106673319:AAGPVTwb6GYnLfo2cWb7aaDpdqsg-qPffKw
")
ADMIN_USER_ID = int(os.getenv("+254752313311", 0))
SOLANA_RPC_URL = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN is missing in .env")
