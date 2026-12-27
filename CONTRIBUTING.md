# Contributing

Thanks for helping improve Safe Telegram Bot.

## Ground rules
- Never commit a real bot token, `.env` file, password, or personal data.
- Keep changes small and focused; one pull request per fix or feature.
- Open or comment on an issue before large changes so work is not duplicated.

## Setup
1. Create a bot with BotFather and keep the token private.
2. `python -m venv .venv` and activate it.
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own token there.
5. Run `python main.py`.

## Before opening a pull request
- Run the tests: `python -m unittest discover -s tests -v`
- Make sure `python -m py_compile main.py handlers/commands.py` passes.
- Describe what changed and how you tested it.

Good first contributions: documentation fixes, clearer error messages,
extra command examples, and test coverage for handlers.
