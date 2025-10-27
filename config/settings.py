import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Bot
    BOT_TOKEN = os.getenv("TOKEN", "YOUR_BOT_TOKEN_HERE")
    COMMAND_PREFIX = "!"
    
    # Channels
    SOURCE_CHANNEL_ID = 1403479442398908576
    TARGET_CHANNEL_ID = 1403479442398908576
    
    # Guild
    GUILD_ID = 1403450551563321364
    
    # Colors
    EMBED_COLOR = 0xFEE75C
    
    # URLs
    THUMBNAIL_URL = "https://cdn.discordapp.com/attachments/1379035278139985970/1382161722026102804/51011-uzi-black.gif"
    IMAGE_URL = "https://cdn.discordapp.com/attachments/1379035278139985970/1382163666471882783/IMG_20250611_051941.png"
    
    # Presence Settings
    PRESENCE_TEXT = "Big Hit Notifications"
    STREAMING_URL = "https://twitch.tv/discord"  # Required for streaming presence

# Create an instance of the settings
settings = Settings()