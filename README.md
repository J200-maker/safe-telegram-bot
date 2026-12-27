# Safe Telegram Bot

Simple Telegram bot. Main code, handlers and config separated. No token in code.

## Setup
1. Create bot with BotFather, copy token.
2. `python -m venv .venv`
3. Activate venv.
4. `pip install -r requirements.txt`
5. Copy `.env.example` to `.env`, add token, or set environment variable `TELEGRAM_BOT_TOKEN`.
6. Run: `python main.py`

## Dependencies
python-telegram-bot

## Structure
main.py, handlers/commands.py, .env.example, requirements.txt

## Tests
`python -m unittest discover -s tests -v`

## Contributing
See CONTRIBUTING.md. Never commit a real token or personal data.

## License
MIT - see LICENSE.
