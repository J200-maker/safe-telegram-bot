import asyncio
import unittest
from unittest.mock import AsyncMock, MagicMock

from handlers.commands import help_command, start


def make_update():
    update = MagicMock()
    update.message.reply_text = AsyncMock()
    return update


class HandlerTests(unittest.TestCase):
    def test_start_replies(self):
        update = make_update()
        asyncio.run(start(update, MagicMock()))
        update.message.reply_text.assert_awaited_once_with("Hello! I am your Telegram bot. Send /help to see what I can do.")

    def test_help_lists_commands(self):
        update = make_update()
        asyncio.run(help_command(update, MagicMock()))
        text = update.message.reply_text.await_args.args[0]
        self.assertIn("/start", text)
        self.assertIn("/help", text)


if __name__ == "__main__":
    unittest.main()
