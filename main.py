import discord
from discord.ext import commands
import random

intents= discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents = intents)

bot.event

async def on_ready():
    print(f'Bot aktif: {bot.user}')


bot.command()
async def öneri(ctx):
    öneriler= ["Malzemeler : plastik şişesi,eski bir kavanoz,boya,boncuk,gazete,cd,dvd,konserve kutu,ip",
               "yapabilecekleriniz : Plastik Şişelerden Saksı",
               "Cam Kavanozdan Lamba / Mumluk",
               "Gazete ve Dergilerden Sepet",
               "CD ve DVD’lerden Mozaik Ayna / Çerçeve",
               "Konserve Kutularından Kalemlik"]
    await ctx.send(random.choice(öneri))


bot.run("MTQxMTAxODYxNTkyMjIzMzM3NA.GfnGlT.u4Ap99zKNkXM9MQbEyFkPYhcxJN9ERIj3bcV8k")
