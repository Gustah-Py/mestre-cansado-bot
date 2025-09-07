
import json
from pathlib import Path
from discord.ext import commands

DATA_PATH = Path("data")
DATA_PATH.mkdir(exist_ok=True)
INV_FILE = DATA_PATH / "inventory.json"

def load_all():
    if not INV_FILE.exists():
        return {}
    try:
        return json.loads(INV_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_all(db: dict):
    INV_FILE.write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")

class Inventario(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.group(name="inventario", aliases=["inv"], invoke_without_command=True)
    async def inv_group(self, ctx: commands.Context):
        await ctx.reply("Use `!inventario ver`, `!inventario add <item> [qtd]`, `!inventario rm <item> [qtd]`.")

    @inv_group.command(name="ver")
    async def ver(self, ctx: commands.Context, membro: commands.MemberConverter = None):
        target = membro or ctx.author
        db = load_all()
        bag = db.get(str(ctx.guild.id), {}).get(str(target.id), {})
        if not bag:
            await ctx.reply(f"🎒 **{target.display_name}** não tem itens.")
            return
        content = " | ".join(f"{k}×{v}" for k, v in bag.items())
        await ctx.reply(f"🎒 Inventário de **{target.display_name}** → {content}")

    @inv_group.command(name="add")
    async def add(self, ctx: commands.Context, item: str, qtd: int = 1):
        db = load_all()
        gid = str(ctx.guild.id)
        uid = str(ctx.author.id)
        db.setdefault(gid, {})
        bag = db[gid].setdefault(uid, {})
        bag[item] = bag.get(item, 0) + max(1, qtd)
        save_all(db)
        await ctx.reply(f"➕ Adicionado **{item}×{qtd}** ao seu inventário.")

    @inv_group.command(name="rm")
    async def rm(self, ctx: commands.Context, item: str, qtd: int = 1):
        db = load_all()
        gid = str(ctx.guild.id)
        uid = str(ctx.author.id)
        bag = db.get(gid, {}).get(uid, {})
        if item not in bag:
            await ctx.reply("❌ Você não tem esse item.")
            return
        bag[item] -= max(1, qtd)
        if bag[item] <= 0:
            del bag[item]
        db.setdefault(gid, {})[uid] = bag
        save_all(db)
        await ctx.reply(f"➖ Removido **{item}×{qtd}** do seu inventário.")

async def setup(bot: commands.Bot):
    await bot.add_cog(Inventario(bot))
