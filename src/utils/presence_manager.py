import discord
from config.settings import settings

class PresenceManager:
    def __init__(self, bot):
        self.bot = bot
        self.current_activity = None

    async def setup_presence(self):
        """Set up the bot's initial presence"""
        activity = self._create_activity()
        status = self._get_status()
        
        await self.bot.change_presence(activity=activity, status=status)
        self.current_activity = activity
        
        print(f"Presence set to: {settings.PRESENCE_TYPE} - {settings.PRESENCE_TEXT}")

    def _create_activity(self):
        """Create activity based on presence type"""
        presence_type = settings.PRESENCE_TYPE.lower()
        text = settings.PRESENCE_TEXT

        if presence_type == "streaming":
            return discord.Streaming(
                name=text,
                url=settings.STREAMING_URL
            )
        elif presence_type == "playing":
            return discord.Game(name=text)
        elif presence_type == "listening":
            return discord.Activity(type=discord.ActivityType.listening, name=text)
        elif presence_type == "watching":
            return discord.Activity(type=discord.ActivityType.watching, name=text)
        elif presence_type == "competing":
            return discord.Activity(type=discord.ActivityType.competing, name=text)
        else:
            # Default to playing
            return discord.Game(name=text)

    def _get_status(self):
        """Get discord status from settings"""
        status_map = {
            "online": discord.Status.online,
            "idle": discord.Status.idle,
            "dnd": discord.Status.dnd,
            "invisible": discord.Status.invisible
        }
        return status_map.get(settings.STATUS.lower(), discord.Status.online)

    async def update_presence(self, activity_type=None, text=None, url=None, status=None):
        """Dynamically update bot presence"""
        # Update settings temporarily for this session
        global settings
        if activity_type:
            settings.PRESENCE_TYPE = activity_type
        if text:
            settings.PRESENCE_TEXT = text
        if url:
            settings.STREAMING_URL = url
        if status:
            settings.STATUS = status

        await self.setup_presence()

    def get_current_presence(self):
        """Get current presence information"""
        return {
            "activity": self.current_activity,
            "status": settings.STATUS
        }