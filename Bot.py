import requests
import os
import discord
from discord.ext import commands
import random

description = """An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here."""

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)


@bot.event
async def on_ready():
    # Tell the type checker that User is filled up at this point
    assert bot.user is not None

    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return


    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)


@bot.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    # Joined at can be None in very bizarre cases so just handle that as well
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')


@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command()
async def flip(ctx):
    lado = random.choice(["cara", "cruz"])  
    await ctx.send(f"La moneda ha caido en: {lado}")


@bot.command()
async def numbergenerator(ctx, min: int, max: int):

    if min > max:
        await ctx.send("Error: min should be less than or equal to max.")
        return
    number = random.randint(min, max)
    await ctx.send(f"Random number between {min} and {max}: {number}")
@bot.command()

async def dado(ctx):
    await ctx.send(random.randint(1, 6))

@bot.command(name='meme')
async def meme(ctx):

    normales = ['meme1.jpeg', 'meme2.jpeg', 'meme3.jpeg']
    dorados = ['meme4.jpg', 'meme5.jpg']
    legendarios = ['meme6.jpeg']

    suerte = random.randint(1, 100)

    if suerte <= 70:
        rareza = "NORMAL"
        meme = random.choice(normales)

    elif suerte <= 90:
        rareza = "DORADO"
        meme = random.choice(dorados)

    else:
        rareza = "LEGENDARIO"
        meme = random.choice(legendarios)

    imagen = discord.File(f'images/{meme}')

    await ctx.send(
        content=f"Rareza: **{rareza}",
        file=imagen
    )

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command('manualidad')
async def manualidad(ctx):
    manualidades = random.choice(os.listdir('manualidades'))
    with open(f'manualidades/{manualidades}', 'rb') as f:
        picture = discord.File(f)
        await ctx.send(file=picture)

@bot.command('duracion')
async def duracion(ctx):
    objetos = [
        'Botella de plástico = 450 años',
        'Cigarrillo = 1 a 5 años',
        'Cáscara de banana = 2 a 5 semanas',
        'Pila = 100 años o más',
        'Papel de periódico = 6 semanas',
        'Lata de aluminio = 80 a 200 años',
        'Bolsa de plástico = 10 a 20 años',
        'Botella de vidrio = 1 millón de años'
    ]

    desecho = random.choice(objetos)

    await ctx.send(f"El objeto seleccionado es {desecho}")

bot.run('token')
