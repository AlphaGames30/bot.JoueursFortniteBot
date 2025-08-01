import discord
from discord.ext import commands
import os

token = os.getenv('DISCORD_TOKEN')
intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents) 

bot.tree.command()
async def multiplication(interaction: discord.Interaction, nombre1: int, nombre2: int):
  await interaction.response.send_message(f' {nombre1} X {nombre2} = {nombre1 * nombre2}')

@bot.event
async def on_ready():
  print(f' connécté en tant que {bot.user}')
  try:
    synced = await bot.tree.sync()
    print(f"{len(synced)} commandes(s) syncronisé(s)")
  except Exception as e:
    print(e)
  
bot.run(token=token)