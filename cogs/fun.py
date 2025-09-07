
import random
import discord
from discord.ext import commands, tasks

STATUS_LINES = [
    "Narrando de olho fechado",
    "Rolando 1 atrás de 1",
    "Ouvindo players chorarem",
    "Jogando dado com sono",
]

FRASES_MESTRE = [
    "Vocês realmente vão abrir aquela porta sem checar armadilhas?",
    "O dragão é amistoso… até não ser mais.",
    "Regra da casa: quem traz comida ganha +1 moral.",
    "Crítico falhou? Acontece com os melhores (e com vocês).",
]

EVENTOS = [
    "Uma taverna oferece um concurso de contos – prêmio: mapa enigmático.",
    "Um goblin perdido pede ajuda para encontrar sua tribo.",
    "Mercador misterioso vende poção sem rótulo por preço de banana.",
    "A cidade anuncia caça a um slime gigante no esgoto.",
]

class Fun(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self.rotate_status.start()

    def cog_unload(self):
        self.rotate_status.cancel()

    @tasks.loop(minutes=5)
    async def rotate_status(self):
        try:
            line = random.choice(STATUS_LINES)
            await self.bot.change_presence(activity=discord.Game(name=line))
        except Exception:
            pass

    @commands.command(name="mestre")
    async def mestre(self, ctx: commands.Context):
        await ctx.reply(random.choice(FRASES_MESTRE))

    @commands.command(name="evento")
    async def evento(self, ctx: commands.Context):
        await ctx.reply(f"🎭 **Evento aleatório:** {random.choice(EVENTOS)}")

    @commands.command(name="ping")
    async def ping(self, ctx: commands.Context):
        await ctx.reply(f"Pong! Latência: {round(self.bot.latency*1000)} ms")

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return
        txt = message.content.lower()
        if "crítico falhou" in txt or "critico falhou" in txt or "critico 1" in txt:
            try:
                await message.add_reaction("🤦")
            except Exception:
                pass
        await self.bot.process_commands(message)

async def setup(bot: commands.Bot):
    await bot.add_cog(Fun(bot))
