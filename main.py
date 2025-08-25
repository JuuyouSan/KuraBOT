import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import asyncio
import random

# load env
load_dotenv()
token = os.getenv('DISCORD_TOKEN')

# setting up intents and logging
handler = logging.FileHandler(filename='discord.log', encoing='etf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.memebrs = True

# create bot
KuraBot = commands.Bot(command_prefix="KuraBot!", intents=intents)

# Configuration
TARGET_USERID = 00
MESSAGE_CHANCE = 0.07 # 7% chance 
MIN_DELAY = 1 # 1 second (testing rn)

MESSAGES = [
    "Hi",
    "Hello",
    "How are you?"
]

last_message_time = 0

@KuraBot.event
async def on_ready():
    print(f"{KuraBot.user} is connected")

@KuraBot.event
async def on_message(message):
    if message.author == KuraBot.user:
        return
    
    await KuraBot.process_commands(message)
    await random_message(message)

async def random_message(trigger_message):
    global last_message_time
    
    current_time = asyncio.get_event_loop().time()
    if TARGET_USERID in last_message_time:
        time_since_last_message = current_time - last_message_time[TARGET_USERID]
        if time_since_last_message < MIN_DELAY:
            return
    
    if random.random() < MESSAGE_CHANCE:
        try:
            target_user = await KuraBot.fetch_user(TARGET_USERID)

        except Exception as e:
            print(f"Error sending message: {e}")
