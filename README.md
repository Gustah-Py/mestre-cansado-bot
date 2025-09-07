
# MestreCansado — PLUS (Discord.py)
Bot de RPG completo: **rolagens**, **vantagem/desvantagem**, **fichas**, **inventário**, **loot com raridade**, **gerador de quests**, **config por servidor**, **boas-vindas**, **status rotativo** e **reações**.

## Comandos
- 🎲 `!roll 1d20+3`, `!adv 1d20`, `!dis 1d20`
- 📖 `!ficha criar` / `!ficha ver` / `!ficha set HP 22`
- 🎒 `!inventario ver` / `!inventario add <item> [qtd]` / `!inventario rm <item> [qtd]`
- 💰 `!loot [comum|incomum|raro|lendario]`
- 🗺️ `!quest [facil|media|dificil|epica]`
- ⚙️ `!config` mostra; `!config set prefix ?`; `!config set modo serio|zuera`; `!config set idioma pt|en`; `!config set welcome_enabled on|off`; `!config set welcome_channel #canal`
- 😴 `!mestre`, `!evento`, `!ping`

## Rodando
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows (ou: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env     # Linux/Mac: cp .env.example .env
# edite .env e preencha DISCORD_TOKEN
python main.py
```

### Intents no Discord
Ative no Developer Portal:
- **MESSAGE CONTENT INTENT**
- **SERVER MEMBERS INTENT** (para boas-vindas)

## Dados
JSONs em `data/`: `characters.json`, `inventory.json`, `config.json`.
