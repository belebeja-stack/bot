# Importando las librerias necesarias.
import discord 
from discord.ext import commands


# Configurar los permisos del bot.
intents = discord.Intents.default()
intents.message_content = True


# Crear el bot y asignarle un prefijo. 
bot  = commands.Bot(command_prefix = '!' , intents = intents)


# Creando el primer comando del bot.
@bot.command(name = "saludar")
async def saludar(ctx):
    await ctx.send("¡Hola Marti ♥. ¿Como estas?. ¿En que te puedo ayudar?.")




# Creando el segundo comando del bot.
@bot.command(name = "horario")
async def horario(ctx , dia_semana):

    lista_semanal = {
        "lunes" :    ["Tecnologia"],
        "martes" :   ["Educacion Fisica"],
        "miercoles": ["Educacion Fisica", "Musica", "Ingles"],
        "jueves" :   ["Informatica", "Arte"],
        "viernes" :  ["Catequesis", "Tecnologia"],
        "sabado" :   ["Deportes"]
    }

    await ctx.send(lista_semanal[dia_semana])



import random

@bot.command(name = "emojis")
async def emojis(ctx):
    mis_emojis = ["🐈", "🐾", "🎀", "🍓", "✨", "☁️", "🌸", "🧸", "🎧", "🤍", "🦋"]
    emoji_aleatorio = random.choice(mis_emojis)
    await ctx.send(emoji_aleatorio)



@bot.command()
async def add(ctx, left: int, right: int):
    await ctx.send("El resultado es:")
    await ctx.send(left + right)
    await ctx.send("🧮👌🧮")




import random

@bot.command()
async def chiste(ctx):
    chistes = [
        "¿Qué le dice una taza a otra? ¡Qué ta-za-ciendo! ☕",
        "¿Por qué los pájaros no usan Facebook? Porque ya tienen Twitter. 🐦",
        "¿Cuál es el pez que más brilla? El luuuu-pe-z. 🐟✨",
        "¿Qué hace un perro con un taladro? ¡Ta-ladrando! 🐶",
        "¿Cómo se dice pañuelo en japonés? Saka-moko. 🤧"
    ]
    await ctx.send(random.choice(chistes))
    await ctx.send("😁😂🤣😂😁")



@bot.command()  
async def repeat(ctx, times: int, *, content='repeating...'):
    for i in range(times):
        await ctx.send(content)



# Encender el bot.
bot.run("TOKEN")
