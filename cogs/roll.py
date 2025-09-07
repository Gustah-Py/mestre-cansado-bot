
from discord.ext import commands
from utils.dice import roll, roll_adv, roll_dis, DiceError

class Roll(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.command(name="roll")
    async def roll_cmd(self, ctx: commands.Context, *, expr: str):
        try:
            total, rolls, mod = roll(expr)
            detail = " + ".join(map(str, rolls))
            if mod:
                detail += f" {mod:+d}"
            await ctx.reply(f"🎲 **{expr}** → **{total}**  (`{detail}`)")
        except DiceError as e:
            await ctx.reply(f"❌ {e}")

    @commands.command(name="adv")
    async def adv_cmd(self, ctx: commands.Context, *, expr: str):
        try:
            higher, lower = roll_adv(expr)
            await ctx.reply(f"🟩 Vantagem **{expr}** → **{higher}** (outro: {lower})")
        except DiceError as e:
            await ctx.reply(f"❌ {e}")

    @commands.command(name="dis")
    async def dis_cmd(self, ctx: commands.Context, *, expr: str):
        try:
            lower, higher = roll_dis(expr)
            await ctx.reply(f"🟥 Desvantagem **{expr}** → **{lower}** (outro: {higher})")
        except DiceError as e:
            await ctx.reply(f"❌ {e}")

async def setup(bot: commands.Bot):
    await bot.add_cog(Roll(bot))
