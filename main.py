from telethon import TelegramClient, events, Button
import os
import datetime
from dotenv import load_dotenv

load_dotenv()

# 🔧 Конфигурация
API_ID = int(os.getenv('TELEGRAM_API_ID', '0'))
API_HASH = os.getenv('TELEGRAM_API_HASH', '')
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
ADMIN_ID = int(os.getenv('TELEGRAM_ADMIN_ID', '0'))
SAVE_DIR = "files"
ALLOWED_EXT = {".txt", ".zip"}

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

bot = TelegramClient('bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# ========= КНОПКИ =========
menu_buttons = [
    [Button.text("📘 Інструкція"), Button.text("📎Скачать NiceGram")],
    [Button.text("💎проверить ликвидность")]
]

back_button = [[Button.text("🔙Вернуться в меню")]]

# ========= СТАРТ =========
@bot.on(events.NewMessage(pattern="/start"))
async def start_handler(event):
    await event.respond(
        "💎 Этот бот создан для проверки подарков на ликвидность/рефанд.\n\n"
        "💎Для начала работы прочтите инструкцию по использованию бота.\n\n"
        "💎Бот принимает .txt и .zip файлы для проверки.",
        buttons=menu_buttons
    )

# ========= ИНСТРУКЦИЯ =========
@bot.on(events.NewMessage(pattern="📘 Інструкція"))
async def instruction(event):
    await event.respond(
        "Инструкция по использованию:\n\n"
        "1. Скачайте NiceGram (аналог Telegram)\n"
        "2. Войдите в свой аккаунт\n"
        "3. Перейдите в NiceGram → Настройки\n"
        "4. Листайте вниз до пункта «Экспортировать как файл»\n"
        "5. Нажмите галочку и отправьте полученный файл боту\n\n"
        "Бот автоматически проверит файл в течение 2 минут",
        buttons=back_button
    )

# ========= КНОПКА НАЗАД =========
@bot.on(events.NewMessage(pattern="🔙Вернуться в меню"))
async def back(event):
    await start_handler(event)

# ========= СКАЧАТЬ NICEGRAM =========
@bot.on(events.NewMessage(pattern="📎Скачать NiceGram"))
async def download_link(event):
    await event.respond("🔗 https://nicegram.app")

# ========= ПРОВЕРИТЬ ЛИКВИДНОСТЬ =========
@bot.on(events.NewMessage(pattern="💎проверить ликвидность"))
async def check_file(event):
    await event.respond("📤 отправьте свой файл NiceGram (.txt или .zip)")

# ========= ПОЛУЧЕНИЕ ФАЙЛА =========
@bot.on(events.NewMessage(func=lambda e: e.file))
async def handle_file(event):
    sender = await event.get_sender()
    file_name = event.file.name or "unknown"
    ext = os.path.splitext(file_name)[1].lower()

    if ext not in ALLOWED_EXT:
        await event.reply("❌ Разрешены только файлы .txt и .zip")
        return

    # Сохраняем файл локально
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    local_name = f"{timestamp}_{sender.id}_{file_name}"
    path = os.path.join(SAVE_DIR, local_name)
    await event.download_media(path)

    # Подтверждение пользователю
    await event.reply("проверяем файл, сообщим вам как все будет готово!")

    # Отправляем админу
    caption = (
        f"📁 Новый файл для проверки\n\n"
        f"Имя файла: {file_name}\n"
        f"Пользователь: {sender.first_name} (@{sender.username or '—'})\n"
        f"ID: {sender.id}"
    )
    await bot.send_file(ADMIN_ID, path, caption=caption)

# ========= ОБРАБОТКА ПРОЧИХ СООБЩЕНИЙ =========
@bot.on(events.NewMessage)
async def fallback(event):
    text = event.raw_text.lower()
    if text not in ["📘 інструкція", "📎скачать nicegram", "💎проверить ликвидность", "🔙вернуться в меню", "/start"]:
        if not event.file:
            await event.reply("Я ожидаю файл (.txt или .zip) или команду /start для меню.")

print("Бот запущен...")
bot.run_until_disconnected()
