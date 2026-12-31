import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"VEX ESPORT connecté : {bot.user}")

    try:
        await bot.tree.sync()
        print("Commandes synchronisées !")
    except Exception as e:
        print(f"Erreur : {e}")


@bot.event
async def on_member_join(member):
    channel = discord.utils.find(
        lambda c: "bienvenue" in c.name.lower(),
        member.guild.text_channels
    )

    if channel is None:
        print("Salon bienvenue introuvable.")
        return

    embed = discord.Embed(
        title="Bienvenue chez VEX ESPORT !",
        description=(
            f"Bienvenue {member.mention} !\n\n"
            "Nous sommes heureux de t'accueillir !"
        ),
        color=0x5865F2
    )

    embed.set_thumbnail(url=member.display_avatar.url)
    embed.set_footer(
        text=f"Membre #{member.guild.member_count}"
    )

    await channel.send(
        content=member.mention,
        embed=embed
    )


@bot.tree.command(name="ping", description="Vérifier le bot")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(
        "VEX ESPORT est opérationnel !"
    )


token = os.getenv("DISCORD_TOKEN")

if not token:
    raise RuntimeError("Token Discord manquant.")

bot.run(token)
