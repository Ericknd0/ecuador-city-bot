
import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    print(f"Bot conectado: {bot.user}")
    try:
        await bot.tree.sync()
        print("Comandos sincronizados")
    except Exception as error:
        print(error)

@bot.tree.command(name="ping", description="Comprueba si el bot funciona")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("¡ECUADOR CITY RP está funcionando!")

if TOKEN:
    bot.run(TOKEN)
else:
    print("Falta configurar DISCORD_TOKEN")
