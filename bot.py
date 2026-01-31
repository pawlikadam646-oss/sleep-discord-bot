import discord
from discord.ext import tasks
from datetime import datetime, time, timedelta
import pytz

TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"
USER_ID = 1188621786242351164  # YOUR Discord user ID
TIMEZONE = pytz.timezone("Europe/Berlin")  # change if needed

WAKE_TIME = time(6, 30)  # 6:30 AM

intents = discord.Intents.default()
intents.presences = True
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    sleep_checker.start()

@tasks.loop(minutes=1)
async def sleep_checker():
    now = datetime.now(TIMEZONE)

    # Next 6:30 AM
    wake_datetime = datetime.combine(now.date(), WAKE_TIME, tzinfo=TIMEZONE)
    if now > wake_datetime:
        wake_datetime += timedelta(days=1)

    time_left = wake_datetime - now
    minutes_left = time_left.total_seconds() / 60

    user = client.get_user(USER_ID)
    if not user:
        return

    # Fetch presence
    for guild in client.guilds:
        member = guild.get_member(USER_ID)
        if member:
            status = member.status
            break
    else:
        return

    is_online = status != discord.Status.offline

    # 🚨 10 MIN WARNING
    if minutes_left <= 10 and is_online:
        await user.send("🚨 **BRO GO TO SLEEP.** 6:30 AM IS COMING. CLOSE DISCORD. 😴")

    # ⏳ 1h BEFORE 8h SLEEP (9:30 PM)
    if wake_datetime - timedelta(hours=9) <= now <= wake_datetime - timedelta(hours=8, minutes=59):
        await user.send("🛌 If you want **8h sleep**, bedtime soon. Start winding down.")

client.run(TOKEN)
