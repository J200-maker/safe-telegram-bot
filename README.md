# safe-telegram-bot

A simple, safe Telegram bot built with python-telegram-bot.

## Setup

1. Create a bot with BotFather and copy its token.
2. Copy `.env.example` to `.env` and set `TELEGRAM_BOT_TOKEN` to your token. Never commit your real token.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the bot:

   ```bash
   python main.py
   ```

## Commands

- `/start` - welcome message
- `/help` - list available commands
