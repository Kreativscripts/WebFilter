# Big Hit Bot 🤖

A Discord bot designed to monitor and forward "Big Hit" notifications from webhook messages to a designated channel with formatted embeds and user mentions.

## Features

- 🎯 **Big Hit Detection**: Automatically detects "Big Hit" embeds from webhook messages
- 📊 **Data Parsing**: Extracts account funds, Korblox status, Headless status, RAP, and more
- 👥 **User Mentioning**: Automatically finds and mentions users who got big hits
- 🎨 **Formatted Embeds**: Beautiful, customized embeds with emojis and images
- 🔄 **Streaming Presence**: Bot shows as streaming with custom status
- ⚡ **Real-time Processing**: Instantly processes incoming webhook messages

## Project Structure

```
bot_project/
├── config/
│   ├── settings.py      # Configuration and environment variables
│   └── emojis.py        # Custom emoji definitions
├── src/
│   ├── bot.py           # Main bot class and event handlers
│   ├── events/
│   │   └── message_handler.py    # Webhook message processing
│   └── utils/
│       ├── embed_parser.py       # Embed data extraction
│       └── validators.py         # Validation functions
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies
├── .env                # Environment variables (create this)
└── LICENSE             # License information
```

## Setup Instructions

### 1. Prerequisites

- Python 3.8 or higher
- Discord Bot Token
- Required permissions in your Discord server

### 2. Installation

1. **Clone or download the project**
   ```bash
   git clone <your-repo-url>
   cd bot_project
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Create environment file**
   Create a `.env` file in the root directory:
   ```env
   BOT_TOKEN=your_discord_bot_token_here
   ```

4. **Configure settings**
   Edit `config/settings.py` with your specific channel IDs and preferences:
   ```python
   SOURCE_CHANNEL_ID = 123456789012345678  # Channel where webhooks post
   TARGET_CHANNEL_ID = 123456789012345678  # Channel where bot sends notifications
   GUILD_ID = 123456789012345678           # Your server ID
   ```

5. **Set up custom emojis**
   Edit `config/emojis.py` with your server's custom emojis:
   ```python
   BALANCE_IN = "<:your_balance_emoji:123456789>"
   KORBLOX_IN = "<:your_korblox_emoji:123456789>"
   # ... etc
   ```

### 3. Discord Bot Setup

1. **Create a Discord Application**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Create a New Application
   - Navigate to the "Bot" section
   - Create a bot and copy the token

2. **Set Bot Permissions**
   - Enable these intents in the Developer Portal:
     - Message Content Intent
     - Server Members Intent
     - Presence Intent (optional)

3. **Invite Bot to Server**
   Use this invite URL (replace CLIENT_ID with your bot's ID):
   ```
   https://discord.com/oauth2/authorize?client_id=CLIENT_ID&permissions=2147485696&scope=bot%20applications.commands
   ```

### 4. Running the Bot

```bash
python main.py
```

The bot should now:
- Show as "Online" in your server
- Display "Streaming Big Hit Notifications" as its status
- Start monitoring the source channel for Big Hit webhooks

## Configuration

### Channel IDs
- **SOURCE_CHANNEL_ID**: The channel where webhook messages are posted
- **TARGET_CHANNEL_ID**: The channel where formatted notifications are sent
- **GUILD_ID**: Your Discord server ID

### Customization
- **Emojis**: Replace all emoji placeholders in `config/emojis.py`
- **Embed Colors**: Modify `EMBED_COLOR` in `config/settings.py`
- **Images/Thumbnails**: Update URLs in `config/settings.py`
- **Presence Text**: Change `PRESENCE_TEXT` in `config/settings.py`

## How It Works

1. **Webhook Detection**: The bot monitors a specific channel for webhook messages with embeds
2. **Big Hit Identification**: Looks for embeds with "Big Hit" in the author name
3. **Data Extraction**: Parses embed fields for account information, items, and values
4. **User Identification**: Attempts to find the user who received the big hit
5. **Notification**: Sends a formatted embed to the target channel with user mention

## Data Extracted

- 💰 Account Balance & Pending Robux
- 📊 Summary Value
- 🎮 Korblox Account Status
- 💀 Headless Account Status  
- 📈 RAP (Recent Average Price)

## Troubleshooting

### Common Issues

1. **Bot not starting**
   - Check if BOT_TOKEN is set correctly in `.env`
   - Verify Python version (3.8+ required)
   - Ensure all dependencies are installed

2. **Messages not being processed**
   - Verify channel IDs in `config/settings.py`
   - Check if the bot has view permissions in both channels
   - Ensure webhook messages contain valid embeds

3. **User mentions not working**
   - Confirm GUILD_ID is correct
   - Check if the bot has member intents enabled
   - Verify user ID extraction from embed footers

### Logs
The bot outputs logs to console including:
- Startup status
- Presence setup confirmation
- Message processing events
- Error messages for debugging

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all configuration values are correct
3. Ensure the bot has proper permissions
4. Check console logs for error messages

## License

This project is licensed under the FAVNC License. See [LICENSE](LICENSE) file for details.

---

**Note**: This bot is designed for specific webhook formats and may require customization for different use cases.
```

## LICENSE

```text
FavNC License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

1. The above copyright notice and this permission notice shall be included in all
   copies or substantial portions of the Software.

2. The Software may not be used for any malicious purposes, including but not
   limited to: hacking, scamming, phishing, or any other illegal activities.

3. The Software may not be used to create or distribute any content that is
   harmful, abusive, discriminatory, or otherwise objectionable.

4. Any modifications to the Software must be clearly marked as such and must
   not be represented as the original software.

5. If you use this Software in a public project or distribute it, you must
   give appropriate credit to the original author.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

For more information: https://docs.favnc.pages.dev/license
```

## Additional Files

You might also want to create these optional files:

### .gitignore
```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# Environment
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

### requirements.txt (updated)
```txt
discord.py>=2.3.0
python-dotenv>=1.0.0
```