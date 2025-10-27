import discord
from discord.ext import commands
from config.settings import settings
from src.events.message_handler import MessageHandler

class BigHitBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True

        super().__init__(
            command_prefix=settings.COMMAND_PREFIX,
            intents=intents
        )
        
        self.message_handler = MessageHandler(self)

    async def setup_hook(self):
        """Called when the bot is starting up"""
        print("✅ Bot is starting up...")

    async def on_ready(self):
        """Called when the bot is ready"""
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')
        
        # Set streaming presence
        await self.set_presence()

    async def set_presence(self):
        """Set the bot's streaming presence"""
        activity = discord.Streaming(
            name=settings.PRESENCE_TEXT,
            url=settings.STREAMING_URL
        )
        
        await self.change_presence(activity=activity, status=discord.Status.online)
        print(f"✅ Presence set to: Streaming {settings.PRESENCE_TEXT}")

    async def on_message(self, message: discord.Message):
        """Handle incoming messages"""
        await self.message_handler.handle_webhook_message(message)
        await self.process_commands(message)