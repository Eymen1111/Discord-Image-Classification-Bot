import discord
from discord.ext import commands
from model import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh: int = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"saved the image to ./{attachment.filename}")
            result = get_class(model_path="model.h5",labels_path="labels.txt",image_path=f"./{attachment.filename}")
            if result == "Aslan":
                await ctx.send("Aslan, Afrika ve Hindistan'a özgü Panthera cinsinden büyük bir kedidir. Kaslı, geniş göğüslü bir gövdesi; kısa, yuvarlak bir kafası; yuvarlak kulakları ve kuyruğunun ucunda koyu, tüylü bir tutamı vardır. Cinsel olarak dimorfiktir; yetişkin erkek aslanlar dişilerden daha büyüktür ve belirgin bir yeleleri vardır.")
            elif result == "Kaplan":
                await ctx.send("Kaplan, kedigiller familyasından etçil bir memeli hayvan türü ve büyük kediler ailesinin dört üyesinden biridir. Panthera cinsinin en büyük kedisidir. Turuncu-kahverengi renge sahip kürkünün üzerindeki, koyu dikey çizgileri ile kolayca tanınabilir.")
            else:
                await ctx.send(f"tanımlanamayan sınıf")
    else:
        await ctx.send("you forgot to upload the image :(")  
