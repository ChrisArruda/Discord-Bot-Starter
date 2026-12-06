import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from discord_bot.bot import MyBot
from discord_bot.utils import database


class StarterTests(unittest.IsolatedAsyncioTestCase):
    async def test_commands_load_without_discord_connection(self):
        bot = MyBot()
        async with bot:
            await bot.setup_hook()
            expected = {
                "tictactoe", "move", "rps", "profile", "set_pronouns",
                "set_birthday", "remove_birthday", "set_team", "teams",
                "my_teams", "notify_settings", "notify",
            }
            self.assertTrue(expected.issubset({c.name for c in bot.commands}))
            self.assertIsNotNone(bot.get_command("notify nfl on"))

    async def test_new_install_has_no_saved_users(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(database, "DATA_DIR", Path(tmp)):
            db = database.Database()
            self.assertEqual(list(db.guilds_dir.iterdir()), [])
            self.assertEqual(db.get_all_users(100), {})
            db.update_user_data(100, 200, pronouns="they/them")
            self.assertEqual(db.get_all_users(100)["200"]["pronouns"], "they/them")
            self.assertEqual(db.get_all_users(101), {})
