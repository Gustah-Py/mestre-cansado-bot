
import os
import asyncio
import logging
from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = os.getenv("BOT_PREFIX", "!")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # para boas-vindas

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s:%(name)s: %(message)s",
)

bot = commands.Bot(command_prefix=PREFIX, intents=intents)

INITIAL_EXTENSIONS = [
    "cogs.roll",
    "cogs.ficha",
    "cogs.inventario",
    "cogs.loot",
    "cogs.quest",
    "cogs.config",
    "cogs.fun",
]

@bot.event
async def on_ready():
    logging.getLogger("bot").info(f"Logado como {bot.user} (id={bot.user.id})")

async def main():
    async with bot:
        for ext in INITIAL_EXTENSIONS:
            await bot.load_extension(ext)
        await bot.start(TOKEN)

if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN não definido no .env")
    asyncio.run(main())
