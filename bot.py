import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = 1535361899787714572

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    channel = bot.get_channel(CHANNEL_ID)
    if channel:
        await channel.send("🚀 **Maxc 100x Bot is 24/7 Online on Cloud!**")

bot.run(TOKEN)
