
import random
from discord.ext import commands

TABLE = {
    "comum": ["Poção fraca", "Punhal gasto", "Corda 10m", "Tocha", "Kit de primeiros socorros"],
    "incomum": ["Poção de cura", "Arco curto bem balanceado", "Adaga de prata", "Botas silenciosas"],
    "raro": ["Espada longa flamejante", "Anel de proteção +1", "Capa das sombras", "Bálsamo revitalizante"],
    "lendario": ["Martelo do Trovão", "Orbe do Arcanista", "Armadura do Dragão Ancião"],
}

WEIGHTS = { "comum": 60, "incomum": 28, "raro": 10, "lendario": 2 }

class Loot(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="loot")
    async def loot(self, ctx: commands.Context, raridade: str | None = None):
        """Gera loot aleatório. Opções: comum, incomum, raro, lendario."""
        if raridade:
            key = raridade.lower()
            if key not in TABLE:
                await ctx.reply("Use: comum | incomum | raro | lendario")
                return
        else:
            keys = list(WEIGHTS.keys())
            probs = [WEIGHTS[k] for k in keys]
            key = random.choices(keys, weights=probs, k=1)[0]
        item = random.choice(TABLE[key])
        star = {"comum":"⬜","incomum":"🟩","raro":"🟦","lendario":"🟨"}[key]
        await ctx.reply(f"{star} Loot **{key}** → **{item}**")

async def setup(bot: commands.Bot):
    await bot.add_cog(Loot(bot))
