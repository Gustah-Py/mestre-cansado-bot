
import json
from pathlib import Path
import discord
from discord.ext import commands

DATA_PATH = Path("data")
DATA_PATH.mkdir(exist_ok=True)
CFG_FILE = DATA_PATH / "config.json"

DEFAULTS = {
    "prefix": "!",
    "modo": "zuera",
    "idioma": "pt",
    "welcome_enabled": False,
    "welcome_channel_id": None,
}

def load_all():
    if not CFG_FILE.exists():
        return {}
    try:
        return json.loads(CFG_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_all(db: dict):
    CFG_FILE.write_text(json.dumps(db, ensure_ascii=False, indent=2), encoding="utf-8")

def get_guild_cfg(gid: int) -> dict:
    db = load_all()
    return db.get(str(gid), DEFAULTS.copy())

def set_guild_cfg(gid: int, cfg: dict):
    db = load_all()
    db[str(gid)] = cfg
    save_all(db)

class Config(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.group(name="config", invoke_without_command=True)
    @commands.has_permissions(manage_guild=True)
    async def config_group(self, ctx: commands.Context):
        cfg = get_guild_cfg(ctx.guild.id)
        await ctx.reply(f"⚙️ **Config atual**: prefix=`{cfg['prefix']}`, modo=`{cfg['modo']}`, idioma=`{cfg['idioma']}`, welcome_enabled=`{cfg['welcome_enabled']}`")

    @config_group.command(name="set")
    @commands.has_permissions(manage_guild=True)
    async def set_cmd(self, ctx: commands.Context, chave: str, *, valor: str):
        gid = ctx.guild.id
        cfg = get_guild_cfg(gid)
        chave = chave.lower()
        if chave == "prefix":
            cfg["prefix"] = valor.strip()[0]
        elif chave == "modo":
            if valor.lower() not in ("serio","zuera"):
                await ctx.reply("Use `serio` ou `zuera`.")
                return
            cfg["modo"] = valor.lower()
        elif chave == "idioma":
            if valor.lower() not in ("pt","en"):
                await ctx.reply("Use `pt` ou `en`.")
                return
            cfg["idioma"] = valor.lower()
        elif chave == "welcome_enabled":
            cfg["welcome_enabled"] = valor.lower() in ("on","true","1","sim")
        elif chave == "welcome_channel":
            ch = None
            if len(ctx.message.channel_mentions) > 0:
                ch = ctx.message.channel_mentions[0]
            else:
                ch = discord.utils.get(ctx.guild.text_channels, name=valor.replace("#",""))
            if not ch:
                await ctx.reply("Canal não encontrado. Marque o canal com #.")
                return
            cfg["welcome_channel_id"] = ch.id
        else:
            await ctx.reply("Chave inválida. Use: prefix | modo | idioma | welcome_enabled | welcome_channel")
            return
        set_guild_cfg(gid, cfg)
        await ctx.reply("✅ Config atualizado.")

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        try:
            cfg = get_guild_cfg(member.guild.id)
            if not cfg.get("welcome_enabled"):
                return
            ch_id = cfg.get("welcome_channel_id")
            channel = member.guild.get_channel(ch_id) if ch_id else None
            if not channel:
                return
            msg = f"Bem-vindo, {member.mention}! 🎲 Prepare seu d20!"
            if cfg.get("modo") == "zuera":
                msg = f"{member.mention} chegou! Quem trouxe o café? ☕🎲"
            await channel.send(msg)
        except Exception:
            pass

async def setup(bot: commands.Bot):
    await bot.add_cog(Config(bot))
