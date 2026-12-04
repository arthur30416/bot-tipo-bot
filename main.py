import os
import random
from pathlib import Path

import discord
from discord.ext import commands


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

pasta_do_bot = Path(__file__).resolve().parent
extensoes_de_imagem = {'.png', '.jpg', '.jpeg', '.gif', '.webp'}


@bot.event
async def on_ready():
    print('Estamos logados como', bot.user)


@bot.command()
async def oi(ctx):
    await ctx.send('Olá! Eu sou o bot ' + str(bot.user) + '!')


@bot.command()
async def heh(ctx, count_heh: int = 5):
    if not 1 <= count_heh <= 1000:
        await ctx.send('Escolha um número entre 1 e 1000.')
        return

    await ctx.send('he' * count_heh)


@bot.group(invoke_without_command=True)
async def legal(ctx):
    await ctx.send('Use `$legal eu` ou `$legal friza`.')


@legal.command(name='eu')
async def legal_eu(ctx):
    await ctx.send('Sim, você é legal!')


@legal.command(name='friza')
async def legal_friza(ctx):
    await ctx.send('Não, Friza não é legal.')


@bot.command()
async def repete(ctx, times: int, *, content='repeating...'):
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def roll(ctx, dice: str = ''):
    try:
        quantidade, lados = map(int, dice.lower().split('d'))
    except ValueError:
        await ctx.send('Use o formato NdN. Exemplo `$roll 2d6`.')
        return

    if not 1 <= quantidade <= 100 or not 1 <= lados <= 1000000:
        await ctx.send('Use de 1 a 100 dados, com até 1.000.000 de lados cada.')
        return

    resultados = []
    for i in range(quantidade):
        resultados.append(str(random.randint(1, lados)))

    await ctx.send(', '.join(resultados))


async def enviar_imagem_aleatoria(ctx, nome_da_pasta):
    pasta = pasta_do_bot / nome_da_pasta

    if not pasta.is_dir():
        await ctx.send('Não encontrei a pasta `' + nome_da_pasta + '`.')
        return

    imagens = []
    for arquivo in pasta.iterdir():
        if arquivo.is_file() and arquivo.suffix.lower() in extensoes_de_imagem:
            imagens.append(arquivo)

    if not imagens:
        await ctx.send('A pasta `' + nome_da_pasta + '` está sem imagens.')
        return

    imagem = random.choice(imagens)

    with imagem.open('rb') as arquivo:
        await ctx.send(file=discord.File(arquivo, filename=imagem.name))


@bot.command()
async def meme(ctx):
    imagem = pasta_do_bot / 'images' / 'mem1.png'

    if not imagem.is_file():
        await ctx.send('Não encontrei o arquivo `images/mem1.png`.')
        return

    with imagem.open('rb') as arquivo:
        await ctx.send(file=discord.File(arquivo, filename=imagem.name))


@bot.command()
async def memes(ctx):
    await enviar_imagem_aleatoria(ctx, 'images')


@bot.command()
async def animal(ctx):
    await enviar_imagem_aleatoria(ctx, 'images(1)')

@bot.command()
async def decomposicoes(ctx):
    for nome in os.listdir('images(2)'):
        if nome.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
            with open('images(2)/' + nome, 'rb') as arquivo:
                imagem = discord.File(arquivo)
                await ctx.send(file=imagem)


@bot.command()
async def rima(ctx):
    await ctx.send('falo pra eu rima agora eu vou fala faco meu corre pra cabeca nao abaixa , faco rap com coracao e aqui eu ganhei com esta improvisacao')

bot.run("")

   
