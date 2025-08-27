# 🎲 Lucky Baba Bot

A Telegram bot that predicts "lucky" Baba Ijebu numbers for fun.  
It sends random 5-number tips daily at 9AM (Lagos time).

## Features
- `/start` → Welcome message
- `/tips` → Generate fresh lucky numbers anytime
- Automatic daily tips at 9AM Lagos time

## How to Deploy on Render
1. Fork or upload this repo to your GitHub.
2. Go to [Render.com](https://render.com), create a free account.
3. Create a **New Web Service** and connect your GitHub repo.
4. Add environment variable:
   - `BOT_TOKEN` → Your Telegram bot token from BotFather.
5. Start command:
   ```bash
   python baba_bot.py
   ```
6. Deploy 🚀

Bot will run 24/7 once deployed.
