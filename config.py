import os
from typing import List, Optional

# Required Telegram credentials: set these in Railway Variables.
API_ID: str | int = os.getenv("API_ID", "")
API_HASH: str = os.getenv("API_HASH", "")
SESSION: str = os.getenv("SESSION", "")
BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")

# Optional settings
DB_URL: Optional[str] = os.getenv("DB_URL", "")
OtherSessions: Optional[List[str]] = [
    s.strip() for s in os.getenv("OtherSessions", "").split(",") if s.strip()
]
PREFIX: List[str] = [
    s.strip() for s in os.getenv("PREFIX", ".").split(",") if s.strip()
]
GEMINI_API_KEY: Optional[str] = os.getenv("GEMINI_API_KEY", "")
WEB_URL: Optional[str] = os.getenv("WEB_URL", "")

# Service endpoints used by HazelUB
DazzerBot: str = "@Dazzerbot"
LRCLIB: str = "https://lrclib.net"

# Created by DevsBase & Otazuki. Original license is in LICENSE.
