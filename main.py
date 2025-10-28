from telethon import TelegramClient, events, Button
import os
import datetime
from dotenv import load_dotenv

load_dotenv()

# 🔧 Конфигурация
API_ID = int(os.getenv('TELEGRAM_API_ID', '24525043'))
API_HASH = os.getenv('TELEGRAM_API_HASH', '82d5a321c8bf8ee5891501d6858020a3')
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8327724564:AAHtJlvZb71610HxYGuHd-er_tBkd7368JQ')
ADMIN_ID = int(os.getenv('TELEGRAM_ADMIN_ID', '8101641428'))
SAVE_DIR = "files"
ALLOWED_EXT = {".txt", ".zip"}

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)

bot = TelegramClient('bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# ========= КНОПКИ =========
menu_buttons = [[
    Button.inline("📘 Инструкция", b"instruction"),
    Button.inline("📎Скачать NiceGram", b"nicegram")
], [Button.inline("💎проверить ликвидность", b"check")]]

back_button = [[Button.inline("🔙Вернуться в меню", b"back")]]


# ========= СТАРТ =========
@bot.on(events.NewMessage(pattern="/start"))
async def start_handler(event):
    # Удаляем любую старую клавиатуру
    await event.respond("Загрузка...", buttons=Button.clear())
    # Отправляем меню с inline кнопками
    await event.respond(
        "💎 Этот бот создан для проверки подарков на ликвидность/рефанд.\n\n"
        "💎Для начала работы прочтите инструкцию по использованию бота.\n\n"
        "💎Бот принимает .txt и .zip файлы для проверки.",
        buttons=menu_buttons)


# ========= ОБРАБОТКА INLINE КНОПОК =========
@bot.on(events.CallbackQuery)
async def callback_handler(event):
    data = event.data

    if data == b"instruction":
        await event.edit(
            "Инструкция по использованию:\n\n"
            "1. Скачайте NiceGram (аналог Telegram)\n"
            "2. Войдите в свой аккаунт\n"
            "3. Перейдите в NiceGram → Настройки\n"
            "4. Листайте вниз до пункта «Экспортировать как файл»\n"
            "5. Нажмите галочку и отправьте полученный файл боту\n\n"
            "Бот автоматически проверит файл в течение 2 минут",
            buttons=back_button)

    elif data == b"back":
        await event.edit(
            "💎 Этот бот создан для проверки подарков на ликвидность/рефанд.\n\n"
            "💎Для начала работы прочтите инструкцию по использованию бота.\n\n"
            "💎Бот принимает .txt и .zip файлы для проверки.",
            buttons=menu_buttons)

    elif data == b"nicegram":
        await event.respond(
            "🔗 Ссылка для скачивания NiceGram:\nhttps://nicegram.app")

    elif data == b"check":
        await event.answer("📤 Отправьте свой файл NiceGram (.txt или .zip)",
                           alert=False)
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
        f"ID: {sender.id}")
    await bot.send_file(ADMIN_ID, path, caption=caption)


# ========= ОБРАБОТКА ПРОЧИХ СООБЩЕНИЙ =========
@bot.on(events.NewMessage)
async def fallback(event):
    if event.raw_text and event.raw_text != "/start" and not event.file:
        await event.reply(
            "Я ожидаю файл (.txt или .zip) или команду /start для меню.")


print("Бот запущен...")
bot.run_until_disconnected()
