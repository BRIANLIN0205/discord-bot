import discord
from discord.ext import commands
import os
import asyncio
import traceback

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

def discover_extensions(base_dirs=("cogs")):
    base_path = os.path.dirname(os.path.abspath(__file__))
    extensions = []

    for base_dir in base_dirs:
        dir_path = os.path.join(base_path, base_dir)
        if not os.path.exists(dir_path):
            print(f"⚠️ 資料夾不存在：{dir_path}")
            continue

        for filename in os.listdir(dir_path):
            if filename.endswith(".py") and filename != "__init__.py":
                module = f"{base_dir}.{filename[:-3]}"
                extensions.append(module)

    return extensions

async def load_all_extensions():
    extensions = discover_extensions()
    for ext in extensions:
        try:
            await bot.load_extension(ext)
            print(f"✅ 已載入：{ext}")
        except Exception:
            print(f"❌ 載入失敗：{ext}")
            traceback.print_exc()

@bot.event
async def on_ready():
    print(f"🤖 Bot 已上線：{bot.user} (ID: {bot.user.id})")
    print(f"📡 目前在 {len(bot.guilds)} 個伺服器")

async def start_bot(token: str):
    await load_all_extensions()
    await bot.start(token)

if __name__ == "__main__":
    TOKEN = "discord bot token" #記得改
    
    if not TOKEN:
        TOKEN = input("請輸入 Discord Bot Token: ").strip()

    asyncio.run(start_bot(TOKEN))
