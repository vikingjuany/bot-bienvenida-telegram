import os
import asyncio
from telethon import TelegramClient, events, Button
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")

LINK_TIENDA = "https://apululu.enzona.net"
BOT_CATALOGO = "@catalogo_tienda_bot"
BORRAR_EN_SEGUNDOS = 300  # 0 = no borrar

client = TelegramClient(
    "bot_bienvenida",
    API_ID,
    API_HASH
).start(bot_token=BOT_TOKEN)


@client.on(events.ChatAction)
async def bienvenida(event):
    if not event.user_joined and not event.user_added:
        return

    user = await event.get_user()
    nombre = user.first_name or "bienvenido"

    mensaje = (
        f"👋 **Bienvenido/a {nombre}!**\n\n"
        f"🛒 Compra nuestros productos aquí:\n"
        f"👉 **Apululu**\n\n"
        f"🔍 Para buscar productos escribe en el grupo:\n"
        f"`{BOT_CATALOGO} + Nombre del Producto que buscas`\n\n"
        f"📦 Stock actualizado automáticamente\n\n"
        f"¡Gracias por confiar en nosotros! 🙌"
    )

    botones = [
        [Button.url("🛒 Ir a la tienda", LINK_TIENDA)]
    ]

    msg = await event.respond(mensaje, buttons=botones)

    if BORRAR_EN_SEGUNDOS > 0:
        await asyncio.sleep(BORRAR_EN_SEGUNDOS)
        await msg.delete()


print("🤖 Bot de bienvenida activo...")
client.run_until_disconnected()