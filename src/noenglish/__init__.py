# SPDX-License-Identifier: MIT
# Copyright(c) 2024-2026 spongedsc contributors

import discord
import json
import os
import re
import requests
from discord.ext import commands
from dotenv import load_dotenv
from pathlib import Path

intents = discord.Intents.default()
intents.message_content = True
client = commands.Bot(command_prefix="[[", intents=intents)
words: list[str]

with open(Path(__file__).parent / "silly_words.json", encoding="utf-8") as f:
    words = json.load(f)["words"]

with open("/usr/share/dict/words") as f:  # system file so use system encoding
    words += f.read().splitlines()

words = [re.sub(r'[^a-z]', '', word.lower().strip()) for word in words]
words = [word for word in words if word]


@client.listen("on_message")
async def on_message(msg: discord.Message) -> None:
    await client.process_commands(msg)
    if (
        str(msg.channel.id) != os.getenv("CHANNEL_ID")
        and not os.getenv("CHANNEL_ID") == "everywhere"
    ):
        return

    print("message!")

    if msg.author.bot:
        print("bot :(")
        return

    msg_content = msg.content
    msg_content = msg_content.casefold()

    for c in R"',.!?;\"0123456789:/\()":
        msg_content = msg_content.replace(c, "")

    msg_content = msg_content.split()

    for word in msg_content:
        print(word)
        print(type(words))

        if word.strip() in words:
            print("english!")
            # send message to gulag
            try:
                await msg.delete()
            except discord.Forbidden:
                await msg.channel.send(
                    "I DON'T HAVE DELETE PERMISSIONS PLEASE SAVE ME"
                )
            except Exception as e:
                await msg.channel.send(
                    f"PYTHON ERROR ||{type(e)}: {e}||"
                )
            break  # :P


def main() -> None:
    load_dotenv()
    client.run(os.getenv("DISCORD_TOKEN", "xxx"))
