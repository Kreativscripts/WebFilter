def is_big_hit_embed(embed):
    """Check if embed is a Big Hit embed"""
    if not embed.author or not embed.author.name:
        return False
    
    author_name = embed.author.name.lower()
    return author_name.startswith("big hit") and not author_name.endswith("filtered")

def is_security_embed(embed):
    """Check if embed is a security embed"""
    security_text = "**<:shiny_security:1384197865513156669> ROBLOSECURITY**"
    
    return (
        (embed.title and embed.title.startswith(security_text)) or
        (embed.description and embed.description.startswith(security_text)) or
        any(
            field.name.startswith(security_text) or field.value.startswith(security_text)
            for field in embed.fields
        )
    )