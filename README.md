# Pump.fun Tracker Bot

A Telegram bot that tracks Pump.fun memecoin prices, bonding curve progress, watchlists, and price alerts — using direct Solana on-chain data instead of fragile unofficial APIs.

![Main menu](docs/screenshot-main-menu.png)

---

## Table of Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running Locally](#running-locally-long-polling)
- [Deploying 24/7](#deploying-247-with-webhooks)
- [Commands](#command-reference)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)
- [Security](#security-notes)

---

## Features

- Live price + bonding curve progress read directly from Solana accounts
- Per-user watchlist (`/track`, `/list`)
- Price alerts (`/alert`) checked every 30 seconds
- Interactive inline keyboard main menu (`/start`)
- SQLite persistence — data survives restarts
- Per-user rate limiting (5 commands/min)
- Structured logging + global error handler (bot never crashes on a bad update)

---

## Screenshots

**Main menu (`/start`)**

![Main menu](docs/screenshot-main-menu.png)

**Price query (`/price <mint>`)**

![Price output](docs/screenshot-price.png)

**Alert notification**

![Alert](docs/screenshot-alert.png)

> To generate these: run the bot, open Telegram, take screenshots of each screen, save them under `docs/`, and commit. The README will render them automatically on GitHub.

---

## Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.10+ | Required by dependencies |
| pip | latest | `python -m pip install --upgrade pip` |
| Telegram bot token | — | From [@BotFather](https://t.me/BotFather) |
| Solana RPC URL | — | Public works for testing; use Helius/QuickNode for production |

**Get a bot token:** Open Telegram → search `@BotFather` → `/newbot` → follow prompts → copy the token (`123456:ABC-DEF...`). Treat it as a password.

**Get your numeric Telegram ID:** Message [@userinfobot](https://t.me/userinfobot) — it replies with your ID. You need this for `ADMIN_USER_ID`.

---

## Installation

### 1. Clone the repo

```bash
git clone https://github.com/tessybigshark-rgb/Trading-tracking-bot.git 
cd pumpfun-tracker-bot


## To Create a virtual environment
```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows CMD
venv\Scripts\activate.bat

# Windows PowerShell
venv\Scripts\Activate.ps1

## To  Install dependencies

pip install -r requirements.txt




