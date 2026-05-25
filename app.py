import discord
from discord.ext import commands
from modelo import predict_image

intents=discord.Intents.default()
intents.message_content = True

bot=commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot esta en linea, ve a tu servidor de discord")

@bot.command()
async def check(ctx):
    await ctx.send("Ingresa una imagen para clasificarla")

    def verificar(mensaje):
        return mensaje.author == ctx.author and len(mensaje.attachments) > 0
    
    try:
        mensaje= await bot.wait_for("message", timeout=60)
        archivo=mensaje.attachments[0]
        image_name=mensaje.attachments[0].filename
        await archivo.save(f"imag/{image_name}")
        await ctx.send("Imagen recibida, guardada en la carpeta imag")
        await ctx.send("Imagen recibida, procesando....")
        resultado=predict_image(image_path=f"imag/{image_name}", model_path="keras_model.h5", labels_path="labels.txt")
        await ctx.send(f"Resultado de la clasificacion: {resultado}")  
    except:
        await ctx.send("No se recibio ninguna imagen en el tiempo establecido")





bot.run("MTQzOTc4NTI1NDgzODg2NTk4Mg.GFj8WJ.QYJeZmmgJk3d13Yb-G1UUtGc2fbpg-dIrtzqq0")
