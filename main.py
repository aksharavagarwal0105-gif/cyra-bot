import discord
from discord.ext import commands
import os, random

bot = commands.Bot(command_prefix="!", intents=discord.Intents.default())

@bot.event
async def on_ready():
    await bot.tree.sync()
    print("Bot online 💖")

@bot.tree.command(name="say")
async def say(interaction: discord.Interaction, message: str):
    await interaction.response.send_message(message)

@bot.tree.command(name="ship")
async def ship(interaction: discord.Interaction, a: str, b: str):
    p = random.randint(40,100)
    await interaction.response.send_message(f"💞 {a} x {b} = {p}%")

bot.run(os.getenv("MTQ2MzUxODMzNDM4ODUzNTQ4MQ.GY4TR9.Lv5lrqvkxg8ej6gR3Tq-EPcU1G0RQwg8ahSu4A"))
