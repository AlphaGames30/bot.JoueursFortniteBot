import discord
from discord.ext import commands
import os

token = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.all()
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print('Bot is ready!')

bot.run(token=token)

bot.tree.command()
async def hello_world(context):
 await context.send("bonjour tous le monde")

bot.command()
async def decompte (context, delai: int):
  await context.send("départ dans...")
  for i in range(delai, 0, -1):
    await context.send(i)
  await context.send("fin du décompte")

bot.command()
async def répéter(interaction: discord.Interaction, nombre: int, message:
str):
  for _ in range(nombre):
   await interaction.followup.send(message)
