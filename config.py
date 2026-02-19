from __future__ import annotations

import os
from typing import Optional

from dotenv import load_dotenv


def get_gemini_api_key() -> Optional[str]:
    """Load Gemini API key from environment; return None if missing."""
    load_dotenv(override=False)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    return api_key or None
