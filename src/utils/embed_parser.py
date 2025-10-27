import re
from config.emojis import emojis

class EmbedParser:
    @staticmethod
    def parse_big_hit_embed(embed):
        """Extract values from Big Hit embed"""
        korblox_value = headless_value = balance_value = pending_value = summary_value = rap_value = None

        for field in embed.fields:
            lines = field.value.splitlines()

            if field.name == f"{emojis.BALANCE_IN} Account Funds":
                for val_line in lines:
                    parts = val_line.split()
                    if len(parts) >= 2:
                        if parts[0] == "Balance":
                            balance_value = parts[1]
                        elif parts[0] == "Pending":
                            pending_value = parts[1]

            elif field.name == f"{emojis.WHITE_CHART} Summary":
                summary_value = field.value.strip()

            elif field.name == f"{emojis.WHITE_MONEYBAG} Purchases":
                for line in lines:
                    parts = line.split()
                    if len(parts) >= 2:
                        if parts[0] == "Limiteds":
                            rap_value = parts[1]
                        elif parts[0] == "Summary":
                            summary_value = parts[1]

            for line in lines:
                if line.startswith(emojis.KORBLOX_IN):
                    parts = line.split()
                    if len(parts) >= 2:
                        korblox_value = parts[1]
                elif line.startswith(emojis.HEADLESS_IN):
                    parts = line.split()
                    if len(parts) >= 2:
                        headless_value = parts[1]

        # Return with fallback values
        return {
            "korblox": korblox_value or "False",
            "headless": headless_value or "False",
            "balance": balance_value or "0",
            "pending": pending_value or "0",
            "summary": summary_value or "0",
            "rap": rap_value or "0"
        }

    @staticmethod
    def extract_user_id_from_footer(footer_text):
        """Extract user ID from footer text"""
        if not footer_text:
            return None
        
        user_id_match = re.search(r"\b\d{17,20}\b", footer_text)
        return user_id_match.group() if user_id_match else None