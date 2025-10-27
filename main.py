from src.bot import BigHitBot
from config import settings

def main():
    """Main entry point for the bot"""
    bot = BigHitBot()
    bot.run(settings.BOT_TOKEN)

if __name__ == "__main__":
    main()