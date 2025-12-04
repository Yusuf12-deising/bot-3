import os
import asyncio
import logging
from discord.ext import commands
import discord

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("DİSCORD_TOKEN")
if not TOKEN:
    raise SystemExit("Please set the DISCORD_TOKEN environment variable (Render secret).")

# Optional: set WELCOME_CHANNEL_ID environment variable to a channel ID (integer).
WELCOME_CHANNEL_ID = os.getenv("1414214666489561190")

intents = discord.Intents.default()
intents.members = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

async def find_channel(guild):
    """Resolve a channel to send welcome/leave messages.
    Priority:
     1) WELCOME_CHANNEL_ID env var (if valid)
     2) guild.system_channel
     3) first text channel the bot can send messages to
    """
    if WELCOME_CHANNEL_ID:
        try:
            ch = guild.get_channel(int(WELCOME_CHANNEL_ID))
            if ch and ch.permissions_for(guild.me).send_messages:
                return ch
        except Exception:
            pass

    if guild.system_channel and guild.system_channel.permissions_for(guild.me).send_messages:
        return guild.system_channel

    for c in guild.text_channels:
        if c.permissions_for(guild.me).send_messages:
            return c
    return None

@bot.event
async def on_ready():
    print(f"Bot ready as {bot.user} (id: {bot.user.id})")
    # start status rotation task
    bot.loop.create_task(status_rotator())

async def status_rotator():
    statuses = ["Developed By Dravion", "Legend Cheats"]
    idx = 0
    await bot.wait_until_ready()
    while not bot.is_closed():
        try:
            activity = discord.Game(name=statuses[idx % len(statuses)])
            await bot.change_presence(status=discord.Status.online, activity=activity)
            idx += 1
        except Exception as e:
            print("Failed to change presence:", e)
        await asyncio.sleep(5)  # rotate every 5 seconds

@bot.event
async def on_member_join(member):
    guild = member.guild
    ch = await find_channel(guild)
    if ch:
        # member_count already includes the new member
        msg = f"Legend Cheats'a Hoşgeldin {member.mention} senin sayende {guild.member_count} kişi olduk!"
        try:
            await ch.send(msg)
        except Exception as e:
            print("Failed to send welcome message:", e)

@bot.event
async def on_member_remove(member):
    guild = member.guild
    ch = await find_channel(guild)
    if ch:
        # guild.member_count reflects the current count (after removal)
        msg = f"{member.mention} aramızdan ayrıldı. sensiz {guild.member_count} kişi kaldık."
        try:
            await ch.send(msg)
        except Exception as e:
            print("Failed to send leave message:", e)

if __name__ == '__main__':
    bot.run(TOKEN)
