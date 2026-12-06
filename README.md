# Discord Bot Starter

A blank-slate Python Discord bot with Tic-Tac-Toe, Lord of the Rings Rock-Paper-Scissors, profiles, birthdays, favorite teams, and optional NFL notifications. Fork it to build your own bot.

## Set up your own bot

1. Fork or clone this repository. In the project folder, create a virtual environment with `python -m venv .venv`, then activate it.
2. Run `python -m pip install -r requirements.txt`.
3. In the Discord Developer Portal, create your own application and bot. Enable **Message Content Intent** under **Bot** for prefix commands. Install the bot in a test server with the `bot` and `applications.commands` scopes. Give it View Channels, Send Messages, and Embed Links permissions in the channels where you want it to respond.
4. Copy `.env.example` to `.env` and fill in `DISCORD_TOKEN` with your **own bot token**. Never commit or share it.
5. Run `python run.py`. Try `!help` in your server.

## Commands

- **Games:** `!tictactoe` (or `!ttt`), `!move <1–9>`, `!rps <orc|hobbit|elf>`
- **Profiles:** `!profile [@user]`, `!set_pronouns <pronouns>`, `!set_birthday <MM> <DD>`, `!remove_birthday`
- **Teams:** `!teams [league]`, `!set_team <league> <team>`, `!my_teams [@user]`
- **NFL:** Set your favorite NFL team, then use `!notify nfl on` or `!notify nfl off`. A member with Manage Server can set the announcement channel using `!notify nfl channel [#channel]`. Use `!help notify nfl` for more commands.

Most games, profile, and team commands are also available as slash commands. If your server has a system channel, the bot can use it for birthday announcements. Profiles can be shown to users in the same server, so only enter information you're comfortable sharing there.

## Keep runtime data out of Git

Every install starts with no saved profiles, server settings, or game stats. The bot creates local files under `data/` as it's used. Keep that directory, `.env`, and any backups out of Git. They may contain Discord IDs, birthdays, or other personal information. Before pushing, run `git diff --cached --name-only` and review what you're about to publish. Do not force-add files that Git ignores.

## Local checks

Run `python -m unittest discover -s tests`. The tests check command loading and clean storage without logging in to Discord.

## License

[MIT](LICENSE)
