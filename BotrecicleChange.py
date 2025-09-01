import discord
import os
import random
from discord.ext import commands
print(os.listdir('pictures'))
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def meme(ctx):
    pictures_random = random.choice(os.listdir('pictures'))
    with open(f'pictures/{pictures_random}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

AllText=[
    'Maceta autoriego con botella PET\n\nIdeal para hierbas (cilantro, albahaca), fácil y barata.\n\nDificultad: fácil\nTiempo: 25–40 min\nMateriales:\n\n1 botella PET (1–1,5 L)\n1 mecha (cordón de algodón, trenza de tela o lana)\nTierra abonada y tu planta/semillas\nCúter o tijeras fuertes\nClavo/punzón (para perforar tapa)\nMarcador, regla\n(Opcional) pintura acrílica, barniz en spray, cuerda decorativa\n\nPasos:\n\nLava y marca. Retira etiqueta. Marca una línea alrededor de la botella a ~⅓ desde la boquilla (ej.: 10–12 cm desde arriba).\nCorta la botella. Separa en dos: “embudo” (parte de la boquilla) y “vaso” (parte inferior).\nPerfora la tapa. Con clavo/punzón, haz un agujero al centro (lo justo para que pase el cordón).\nInstala la mecha. Pasa el cordón por la tapa y haz un nudo adentro para que no se salga. Deja 6–8 cm colgando hacia abajo.\nMonta el sistema. Enrosca la tapa, invierte el “embudo” y colócalo dentro del “vaso”.\nPrepara el sustrato. (Tip) Pon un cuadradito de tela/malla sobre la tapa para que no se salga tierra por el agujero.\nPlanta. Llena el embudo con tierra, coloca la planta o semillas.\nAgrega agua. Llena el depósito (parte inferior) con agua hasta ¾. La mecha absorberá y mantendrá húmeda la tierra.\nDecora (opcional). Pinta el exterior, pega cuerda o pon una etiqueta con el nombre de la planta.\nCuidados. Rellena agua cada 5-10 días (según clima). Lava el depósito 1 vez al mes para evitar algas.\n\nVariantes:\n\nColgante: Haz dos agujeros en el borde del vaso y pasa una cuerda.\nDoble pared fresca: Forra el depósito con cartón o cuerda para proteger del sol.\nMini huerto: Usa botellas de 600 ml para varias hierbas y colócalas en una repisa.',
    'Portalápices magnético con latas de aluminio\n\nIdeal para organizar útiles escolares o herramientas pequeñas.\n\nDificultad: fácil\nTiempo: 20–30 min\nMateriales:\n- 1 lata de aluminio (ej.: atún, maíz, fríjoles)\n- Tijeras o abrelatas seguro\n- Lija fina o lima de uñas (para bordes)\n- Imán plano (o varios pequeños)\n- Pegamento fuerte / silicona caliente\n- Pintura acrílica o cinta decorativa (opcional)\n\nPasos:\n1. Lava y seca la lata. Retira etiquetas y asegúrate de que no quede olor ni residuos.\n2.',
    'Organizador de cajón con cartón reciclado\n\nIdeal para ordenar lápices, maquillaje, herramientas pequeñas.\n\nDificultad: fácil\nTiempo: 30–40 min\nMateriales:\n- Cajas de cartón (de cereal, zapatos o empaques)\n- Regla y marcador\n- Tijeras o cúter\n- Pegamento en barra o silicona caliente\n- Papel decorativo o cinta adhesiva (opcional)\n\nPasos:\n1. Mide el cajón. Anota ancho, largo y alto.\n2. Dibuja las piezas. Marca rectángulos en el cartón que encajen dentro del cajón.\n3. Corta las divisiones. Haz ranuras en la mitad de cada pieza para que puedan encajar entre sí en forma de 'rejilla'.\n4. Arma el organizador. Une las piezas formando divisiones según tus objetos.\n5. Refuerza las uniones. Pega las uniones con silicona caliente o cinta.\n6. Decora. Forra con papel, cinta adhesiva o píntalo.\n7. Ubica y usa. Ponlo dentro del cajón y distribuye tus cosas ordenadamente.\n\nVariantes:\n- Vertical: Haz un organizador para escritorio con cartón y colócalo en posición vertical.\n- Temático: Forra con colores distintos según lo que guardes.\n- Portátil: Agrega una base de cartón más grande para moverlo completo.',
    'Proyecto paso a paso: Lámpara decorativa con frasco de vidrio\n\nIdeal como luz ambiental para habitaciones o terrazas.\n\nDificultad: intermedio\nTiempo: 40–60 min\nMateriales:\n- 1 frasco de vidrio con tapa (tipo mermelada o café)\n- Luces LED a pilas (tipo fairy lights o tira corta)\n- Clavo y martillo (para perforar la tapa)\n- Pintura en spray o acrílica (opcional)\n- Cuerda o alambre para colgar (opcional)\n\nPasos:\n1. Limpia el frasco. Lava bien y quita etiquetas.\n2. Decide el estilo. Puedes dejarlo transparente o pintarlo para dar un efecto difuso.\n3. Haz un agujero en la tapa. Con clavo y martillo, perfora para pasar el cable de las luces (si lo requieren).\n4. Introduce las luces. Coloca las luces LED dentro del frasco y pasa el interruptor por fuera si es necesario.\n5. Decora el exterior. Píntalo, pega cuerda alrededor o usa pintura para vidrio con diseños.\n6. Cierra el frasco. Ajusta la tapa asegurando que las luces queden bien distribuidas.\n7. Ubica la lámpara. Ponla en una mesa, repisa o cuélgala con cuerda.\n\nVariantes:\n- Farol colgante: Usa cuerda o alambre en la tapa para colgarlo.\n- Efecto esmerilado: Rocía el vidrio con pintura translúcida para luz suave.\n- Decoración temática: Mete dentro piedras, conchas o figuras pequeñas junto con las luces.'
    ]
@bot.command()
async def recicle(ctx):
    await ctx.send(random.choice(AllText))

bot.run("")
