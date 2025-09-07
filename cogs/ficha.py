
import json
from pathlib import Path
from discord.ext import commands
import discord

DATA_PATH = Path("data")
DATA_PATH.mkdir(exist_ok=True)
CHAR_FILE = DATA_PATH / "characters.json"

DEFAULT_SHEET = {
    "STR": 10, "DEX": 10, "CON": 10, "INT": 10, "WIS": 10, "CHA": 10,
    "HP": 10
}

def load_all():
    if not CHAR_FILE.exists():
        return {}
    try:
        return json.loads(CHAR_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_all(db: dict):
    CHAR_FILE.write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")

class Ficha(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.group(name="ficha", invoke_without_command=True)
    async def ficha_group(self, ctx: commands.Context):
        await ctx.reply("Use `!ficha criar`, `!ficha ver` ou `!ficha set <atrib> <valor>`.")

    @ficha_group.command(name="criar")
    async def criar(self, ctx: commands.Context):
        db = load_all()
        gid = str(ctx.guild.id)
        uid = str(ctx.author.id)
        db.setdefault(gid, {})
        if uid in db[gid]:
            await ctx.reply("📘 Sua ficha já existe. Use `!ficha ver` ou `!ficha set`.")
            return
        db[gid][uid] = DEFAULT_SHEET.copy()
        save_all(db)
        await ctx.reply("✅ Ficha criada! Use `!ficha ver` para conferir.")

    @ficha_group.command(name="ver")
    async def ver(self, ctx: commands.Context, membro: discord.Member | None = None):
        target = membro or ctx.author
        db = load_all()
        sheet = db.get(str(ctx.guild.id), {}).get(str(target.id))
        if not sheet:
            await ctx.reply("❌ Ficha não encontrada. Crie com `!ficha criar`.")
            return
        attrs = " | ".join(f"{k}: {v}" for k, v in sheet.items())
        await ctx.reply(f"🧙 Ficha de **{target.display_name}** → {attrs}")

    @ficha_group.command(name="set")
    async def set_attr(self, ctx: commands.Context, atributo: str, valor: int):
        atributo = atributo.upper()
        valid = set(DEFAULT_SHEET.keys())
        if atributo not in valid:
            await ctx.reply("Atributo inválido. Use STR/DEX/CON/INT/WIS/CHA/HP.")
            return
        db = load_all()
        gid = str(ctx.guild.id)
        uid = str(ctx.author.id)
        if uid not in db.get(gid, {}):
            await ctx.reply("❌ Crie sua ficha primeiro com `!ficha criar`.")
            return
        db[gid][uid][atributo] = int(valor)
        save_all(db)
        await ctx.reply(f"✏️ {atributo} atualizado para **{valor}**.")

async def setup(bot: commands.Bot):
    await bot.add_cog(Ficha(bot))
