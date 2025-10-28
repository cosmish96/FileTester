# Telegram Bot Project

## Overview
This is a Python-based Telegram bot project using the python-telegram-bot library. The project is set up to allow testing and running of Telegram bot code.

## Project Structure
- `main.py` - Main bot file with example handlers (start, help, echo)
- `.env.example` - Example environment variables file
- `.gitignore` - Git ignore file for Python projects
- `pyproject.toml` - Python project dependencies managed by uv

## Recent Changes
- **October 28, 2025**: Initial project setup with Python 3.11, python-telegram-bot library, and basic bot template

## Configuration
The bot requires a Telegram bot token to run. This should be set as an environment variable:
- `TELEGRAM_BOT_TOKEN` - Your Telegram bot token from @BotFather

## Dependencies
- python-telegram-bot (v22.5) - Telegram Bot API wrapper
- python-dotenv (v1.2.1) - Environment variable management

## How to Run
1. Set your `TELEGRAM_BOT_TOKEN` in the environment secrets
2. Run `python main.py` or use the configured workflow

## User Preferences
- User has existing Telegram bot code they want to test
- Python environment with telegram bot support requested
