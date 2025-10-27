import discord
from discord.ext import commands
from config import settings, emojis
from src.utils.embed_parser import EmbedParser
from src.utils.validators import is_big_hit_embed, is_security_embed

class MessageHandler:
    def __init__(self, bot):
        self.bot = bot
        self.parser = EmbedParser()

    async def handle_webhook_message(self, message: discord.Message):
        """Handle incoming webhook messages"""
        if not self._should_process_message(message):
            return

        big_hit_embed = self._find_big_hit_embed(message.embeds)
        if not big_hit_embed:
            return

        await self._process_big_hit(message, big_hit_embed)

    def _should_process_message(self, message):
        """Check if message should be processed"""
        return (
            message.webhook_id and
            message.channel.id == settings.SOURCE_CHANNEL_ID and
            message.embeds
        )

    def _find_big_hit_embed(self, embeds):
        """Find Big Hit embed in message embeds"""
        for embed in embeds:
            if is_big_hit_embed(embed):
                return embed
        return None

    async def _process_big_hit(self, message, big_hit_embed):
        """Process Big Hit embed and send to target channel"""
        # Parse embed data
        embed_data = self.parser.parse_big_hit_embed(big_hit_embed)
        
        # Create new embed
        new_embed = self._create_output_embed(embed_data)
        
        # Find user mention
        mention = await self._find_user_mention(big_hit_embed, message.embeds)
        
        # Send to target channel
        await self._send_to_target_channel(mention, new_embed)

    def _create_output_embed(self, data):
        """Create formatted output embed"""
        description_text = (
            f"**{emojis.SUMMARY_OUT} Summary: {data['summary']}**\n"
            f"**{emojis.ROBUX_OUT} Balance: {data['balance']}**\n"
            f"**{emojis.ROBUX_OUT} Pending: {data['pending']}**\n"
            f"**{emojis.KORBLOX_OUT} Korblox: {data['korblox']}**\n"
            f"**{emojis.HEADLESS_OUT} Headless: {data['headless']}**\n"
            f"**{emojis.RAP_OUT} RAP: {data['rap']}**"
        )

        embed = discord.Embed(
            title=f"─── {emojis.ZAIWAN_CLOVER} BIG HIT INFO ───",
            description=description_text,
            color=settings.EMBED_COLOR,
        )
        embed.set_thumbnail(url=settings.THUMBNAIL_URL)
        embed.set_image(url=settings.IMAGE_URL)

        return embed

    async def _find_user_mention(self, big_hit_embed, all_embeds):
        """Find user mention from embeds"""
        # Try from Big Hit embed footer first
        if big_hit_embed.footer and big_hit_embed.footer.text:
            user_id = self.parser.extract_user_id_from_footer(big_hit_embed.footer.text)
            if user_id:
                return f"**{emojis.ZAIWAN_GUN} Congrats <@{user_id}>! you got a big hit**"

        # Try from security embed
        big_hit_index = all_embeds.index(big_hit_embed)
        next_index = big_hit_index + 1
        
        if next_index < len(all_embeds):
            security_embed = all_embeds[next_index]
            if is_security_embed(security_embed) and security_embed.footer:
                return await self._get_mention_from_security_footer(security_embed.footer.text)

        return None

    async def _get_mention_from_security_footer(self, footer_text):
        """Get user mention from security embed footer"""
        if not footer_text:
            return None

        guild = self.bot.get_guild(settings.GUILD_ID)
        if not guild:
            return None

        footer_text = footer_text.strip()
        
        # If footer is a user ID
        if footer_text.isdigit():
            user = guild.get_member(int(footer_text))
            if user:
                return f"**{emojis.ZAIWAN_GUN} Congrats {user.mention}! you got a big hit**"
        
        # If footer is a username
        else:
            user = discord.utils.find(
                lambda m: m.name.lower() == footer_text.lower() or 
                         f"{m.name}#{m.discriminator}" == footer_text,
                guild.members
            )
            if user:
                return f"**{emojis.ZAIWAN_GUN} Congrats {user.mention}! you got a big hit**"

        return None

    async def _send_to_target_channel(self, mention, embed):
        """Send message to target channel"""
        target_channel = self.bot.get_channel(settings.TARGET_CHANNEL_ID)
        if not target_channel:
            print("Target channel not found.")
            return

        if mention:
            sent_msg = await target_channel.send(mention, embed=embed)
            await sent_msg.add_reaction(emojis.ZAIWAN_FIRE)
        else:
            print("No valid user mention could be found. Skipping embed forward.")