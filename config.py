import os
import sys

from aiogram.types import BotCommand
from dotenv import load_dotenv

if not load_dotenv():
    print(".env file is not found or not created!", file=sys.stderr)
    sys.exit(1)


OLD_BOT_TOKEN = os.getenv("OLD_BOT_TOKEN")
NEW_BOT_TOKEN = os.getenv("NEW_BOT_TOKEN")
AI_TOKEN = os.getenv("AI_TOKEN")
ADMIN_IDS = {int(x.strip()) for x in os.getenv("ADMIN_IDS", "").split(",") if x.strip()}
REDIS_URL = os.getenv("REDIS_URL")
LOGGING_LEVEL = os.getenv("LOGGING_LEVEL").upper()

try:
    assert LOGGING_LEVEL in ("INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL")
except AssertionError:
    print(
        "LOGGING LEVEL must be debug, info, warning, error or critical!",
        file=sys.stderr,
    )
    sys.exit(1)

commands = [
    BotCommand(command="/start", description="👾 Старт бота"),
]
