# This file makes the config directory a Python package
from .settings import settings
from .emojis import emojis

__all__ = ['settings', 'emojis']