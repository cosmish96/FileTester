from telethon import TelegramClient, events
import os
from dotenv import load_dotenv

load_dotenv()

# 🔧 Конфигурация
API_ID = int(os.getenv('TELEGRAM_API_ID', '0'))
API_HASH = os.getenv('TELEGRAM_API_HASH', '')
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '')
ADMIN_ID = int(os.getenv('TELEGRAM_ADMIN_ID', '0'))

# 📦 Создаём клиента
bot = TelegramClient('bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# 📜 Текст приветствия (оставлен без изменений)
WELCOME_TEXT = """
Привет! 👋
Отправь сюда файл (.txt или .zip), и админ проверит его вручную.
"""

# 🟢 Команда /start
@bot.on(events.NewMessage(pattern='/start'))
async def start_handler(event):
    await event.reply(WELCOME_TEXT)

# 📥 Обработка файлов
@bot.on(events.NewMessage(func=lambda e: e.file))
async def handle_file(event):
    sender = await event.get_sender()
    file_name = event.file.name or "без_имени"
    
    # Разрешаем только .txt и .zip
    if not (file_name.endswith(".txt") or file_name.endswith(".zip")):
        await event.reply("❌ Разрешены только файлы .txt и .zip")
        return
    
    # Отправляем администратору
    await event.reply("✅ Файл принят и отправлен администратору на проверку.")
    await bot.send_message(
        ADMIN_ID,
        f"📂 Новый файл от @{sender.username or sender.id}\nИмя файла: {file_name}"
    )
    await bot.send_file(ADMIN_ID, event.message.media)

# 📨 Ответ администратора пользователю
@bot.on(events.NewMessage(from_users=ADMIN_ID, pattern=r'^/reply (\d+) (.+)'))
async def admin_reply(event):
    try:
        user_id = int(event.pattern_match.group(1))
        text = event.pattern_match.group(2)
        await bot.send_message(user_id, f"📩 Ответ администратора:\n{text}")
        await event.reply("✅ Ответ отправлен пользователю.")
    except Exception as e:
        await event.reply(f"⚠ Ошибка: {e}")

print("Бот запущен...")
bot.run_until_disconnected()
