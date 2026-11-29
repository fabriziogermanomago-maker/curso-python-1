import discord
import random
import os
from discord.ext import commands


# Configurar los privilegios
intents = discord.Intents.default()
intents.message_content = True

# Crear el bot
bot = commands.Bot(command_prefix='#', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')


@bot.command()
async def heh(ctx, count_heh: int = 5):

    if count_heh < 1 or count_heh > 20:
        await ctx.send("Elige un número entre 1 y 20.")
        return

    await ctx.send("he" * count_heh)


@bot.command()
async def kodland(ctx):
    await ctx.send(
        "Kodland es un centro educativo en línea "
        "de programación para niños y jóvenes."
    )

@bot.command()
async def mem(ctx):

    # Buscar la carpeta images
    carpeta = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        'images'
    )

    # Obtener los archivos
    memes = os.listdir(carpeta)

    # Seleccionar un meme aleatorio
    memes = [
        m for m in memes
        if m.lower().endswith(('.jpg', '.jpeg', '.png', '.gif'))
    ]

    if len(memes) == 0:
        await ctx.send("No hay memes disponibles.")
        return

    meme = random.choice(memes)

    # Asignar rareza según el nombre
    rarezas = {
        "mem1.jpeg": "🔵 RARO",
        "mem2.jpeg": "🟣 ÉPICO",
        "mem3.jpg": "🟡 LEGENDARIO",
        "mem4.jpeg": "🔴 MÍTICO"
    }

    rareza = rarezas.get(meme, "⚪ COMÚN")

    # Abrir y enviar el meme
    with open(os.path.join(carpeta, meme), 'rb') as f:
        picture = discord.File(f)

    await ctx.send(
        f"🎰 ¡Has conseguido un meme {rareza}!",
        file=picture
    )



# Obtener el token de forma segura
TOKEN = os.getenv("MTU3NDA5NTM5MjA1ODkwODg2NQ.GEm0RW.lcaAhBPoZ4Als6m6H207Jc-AjYvozaOt7fpS-E")

TOKEN = "MTU3NDA5NTM5MjA1ODkwODg2NQ.GEm0RW.lcaAhBPoZ4Als6m6H207Jc-AjYvozaOt7fpS-E"


bot.run("MTU3NDA5NTM5MjA1ODkwODg2NQ.GEm0RW.lcaAhBPoZ4Als6m6H207Jc-AjYvozaOt7fpS-E")
