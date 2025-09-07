
import random
from discord.ext import commands

OBJ = ["resgatar", "escoltar", "investigar", "recuperar", "derrotar", "negociar"]
ALVO = ["um eremita", "um mercador", "um artefato antigo", "um bando de goblins", "um slime gigante", "um espírito vingativo"]
LOCAL = ["nas ruínas ao norte", "nos esgotos da cidade", "numa floresta enevoada", "no deserto salgado", "numa torre em ruínas", "num porto clandestino"]
RECOMP = ["50 moedas", "uma arma incomum", "um mapa misterioso", "uma poção rara", "favor de um nobre", "montaria temporária"]

DIF_MOD = {"facil": (0, "🙂"), "media": (1, "😐"), "dificil": (2, "😬"), "epica": (3, "🔥")}

class Quest(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="quest")
    async def quest(self, ctx: commands.Context, dificuldade: str | None = None):
        """Gera uma missão. Dificuldades: facil | media | dificil | epica (opcional)"""
        if dificuldade:
            key = dificuldade.lower()
            if key not in DIF_MOD:
                await ctx.reply("Use: facil | media | dificil | epica (ou deixe vazio)")
                return
        else:
            key = random.choice(list(DIF_MOD.keys()))
        _, emoji = DIF_MOD[key]
        txt = f"**Objetivo:** {random.choice(OBJ)} {random.choice(ALVO)} {random.choice(LOCAL)}.\n"
        txt += f"**Recompensa:** {random.choice(RECOMP)}.\n"
        txt += f"**Dificuldade:** {key} {emoji}"
        await ctx.reply(f"🗺️ **Quest Gerada**\n{txt}")

async def setup(bot: commands.Bot):
    await bot.add_cog(Quest(bot))
