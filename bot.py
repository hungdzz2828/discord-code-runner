import discord
from discord.ext import commands
import requests
import os

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot online")

@bot.command()
async def c(ctx, *, code):
    url = "https://wandbox.org/api/compile.json"

    data = {
        "compiler": "gcc-head",
        "code": code
    }

    r = requests.post(url, json=data)
    result = r.json()

    output = result.get("program_output", "No output")

    await ctx.send(f"```{output}```")

bot.run(TOKEN)
