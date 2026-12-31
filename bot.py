import discord
from discord.ext import commands

intents = discord.Intents.all()

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"VEX ESPORT connecté : {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"{len(synced)} commandes synchronisées")
    except Exception as e:
        print(e)

@bot.tree.command(name="ping", description="Vérifier si VEX ESPORT fonctionne")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("VEX ESPORT est opérationnel !")

@bot.tree.command(name="recrutement", description="Informations sur le recrutement")
async def recrutement(interaction: discord.Interaction):
    embed = discord.Embed(
        title="VEX ESPORT - Recrutement",
        description="Tu souhaites rejoindre VEX ESPORT ? Présente ton profil compétitif au staff.",
        color=0x5865F2
    )
    await interaction.response.send_message(embed=embed)

bot.run("TON_TOKEN_ICI")
