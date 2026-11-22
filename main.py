import discord
from password import gen_pass
import random
# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('Hello'):
        await message.channel.send(f"Hi, {message.author}!")
    if message.content.startswith('Hola'):
            await message.channel.send(f"Hola, {message.author}!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")

    elif message.content.startswith('$password'):
        password = gen_pass(10)
        await message.channel.send(f"Tu contraseña generada es: {password}")
    
    else:
        await message.channel.send(message.content)

client.run("MTU3NDA5NTM5MjA1ODkwODg2NQ.GQvemx.FxeYX4F6f7CnbHZtpUB8eV6NKtgWeYrq6MLM8w")
