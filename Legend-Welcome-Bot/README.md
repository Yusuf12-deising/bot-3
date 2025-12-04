Legend Welcome Bot
===================
A simple Discord bot that sends custom welcome and leave messages and rotates presence every 5 seconds.

Features
- On member join: sends
    Legend Cheats'a Hoşgeldin @kişi senin sayende (olan kişi yazcak) kişi olduk!
- On member leave: sends
    @kişi aramızdan ayrıldı. sensiz (olan kişi yazcak) kişi kaldık.
- Presence rotates every 5 seconds between:
    Developed By Dravion
    Legend Cheats

Deployment (Render)
1. Create a new 'Worker' service on Render (or a 'Background Worker').
2. Connect your repo or upload this zip.
3. Set the environment variable DISCORD_TOKEN to your bot token (Render -> Environment -> Secrets).
4. (Optional) Set WELCOME_CHANNEL_ID to a numeric channel ID if you want messages sent to a specific channel.
5. Start the service. Render will run `python bot.py` as defined in Procfile.

Local testing
- Install requirements: pip install -r requirements.txt
- Set DISCORD_TOKEN in your environment, then run: python bot.py

Notes
- Make sure the bot has the 'Server Members Intent' enabled in the Discord Developer Portal (Privileged Gateway Intents).
- The bot must have 'Send Messages' permission in the chosen channel.
