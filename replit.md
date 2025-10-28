# Telegram Bot Project

## Overview
This is a Python-based Telegram bot using the Telethon library. The bot handles file uploads (.txt and .zip), forwards them to an admin for review, and allows the admin to reply to users.

## Project Structure
- `main.py` - Main bot file with Telethon client and event handlers
- `.env.example` - Example environment variables file
- `.gitignore` - Git ignore file for Python projects (includes session files)
- `pyproject.toml` - Python project dependencies managed by uv

## Recent Changes
- **October 28, 2025**: 
  - Set up Telethon-based Telegram bot with user's custom code
  - Configured environment variables for secure credential management
  - Added session file exclusion to .gitignore for security
  - Bot successfully running with file handling and admin notification features

## Configuration
The bot requires four environment variables to run:
- `TELEGRAM_API_ID` - Your Telegram API ID from my.telegram.org
- `TELEGRAM_API_HASH` - Your Telegram API Hash from my.telegram.org
- `TELEGRAM_BOT_TOKEN` - Your bot token from @BotFather
- `TELEGRAM_ADMIN_ID` - Your Telegram user ID for receiving file notifications

## Dependencies
- telethon (v1.41.2) - Telegram client library
- python-dotenv (v1.2.1) - Environment variable management
- telegram (v0.0.1) - Additional Telegram support

## Bot Features
1. **File Upload Handling**: Accepts .txt and .zip files from users
2. **Admin Notifications**: Forwards received files to the admin
3. **Admin Reply System**: Admin can reply to users with `/reply <user_id> <message>`
4. **Welcome Message**: Greets users with instructions when they send /start

## How to Run
1. Set all required environment variables in Replit Secrets
2. Run `python main.py` or use the "Telegram Bot" workflow
3. The bot will create session files automatically (these are excluded from git)

## Security Notes
- All credentials are stored as environment variables
- Telethon session files (*.session, *.session-journal) are excluded from version control
- Never commit API keys or tokens to the repository

## User Preferences
- User has existing Telegram bot code for file handling
- Uses Telethon library for advanced Telegram features
- Russian language interface for bot messages
