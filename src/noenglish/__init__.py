# SPDX-License-Identifier: MIT
# Copyright(c) 2024-2026 spongedsc contributors

import json
import logging
import os
import re
import sys
from pathlib import Path

import discord
from discord.ext import commands
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s | %(name)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

intents = discord.Intents.default()
intents.message_content = True
client = commands.Bot(command_prefix="[[", intents=intents)
words: list[str]

with open(Path(__file__).parent / "silly_words.json", encoding="utf-8") as f:
    words = json.load(f)["words"]

with open("/usr/share/dict/words") as f:  # system file so use system encoding
    words += f.read().splitlines()

words = [re.sub(r"[^a-z]", "", word.lower().strip()) for word in words]
words = [word for word in words if word]


@client.listen("on_message")
async def on_message(msg: discord.Message) -> None:
    await client.process_commands(msg)
    if (
        str(msg.channel.id) != os.getenv("CHANNEL_ID")
        and os.getenv("CHANNEL_ID") != "everywhere"
    ):
        return

    logger.info("message!")

    if msg.author.bot:
        logger.info("bot :(")
        return

    msg_content = msg.content
    msg_content = msg_content.casefold()

    for c in R"',.!?;\"0123456789:/\()":
        msg_content = msg_content.replace(c, "")

    msg_content = msg_content.split()

    for word in msg_content:
        logger.debug(word)
        logger.debug(type(words))

        if word.strip() in words:
            logger.info("english!")
            # send message to gulag
            try:
                await msg.delete()
            except discord.Forbidden:
                logger.error("403 on msg.delete()")
                await msg.channel.send("I DON'T HAVE DELETE PERMISSIONS PLEASE SAVE ME")
            except Exception as e:  # noqa
                await msg.channel.send(f"PYTHON ERROR ||{type(e)}: {e}||")
            break  # :P


def main() -> None:
    load_dotenv()
    token: str | None = os.getenv("DISCORD_TOKEN")
    if token is None:
        logger.critical("no token! please set one in your .env or as an environment variable!")
        sys.exit(1)
    client.run(token, log_handler=None)
