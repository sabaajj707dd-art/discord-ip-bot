import discord
from discord.ext import commands

token = "MTQ0MDQ4MDM5MzgxNDg3MjEwNA.GE7pBk.dzjzrQWXnbDSXtzmm5desk4ydBPTv7I2VPEvZM"

bot = commands.Bot(command_prefix="!")

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

bot.run(token)
