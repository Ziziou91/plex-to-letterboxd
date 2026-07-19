"""Format Plex watch history into a readable string."""

import xml.etree.ElementTree as ET
from datetime import datetime

from requests import Response


def format_watch_history(response: Response) -> str:
    """Parse a Plex watch history response and format it as a readable string.

    Args:
        response: Response object from the Plex history API

    Returns:
        Formatted string of watched movies, one per line
    """
    root = ET.fromstring(response.text)
    items = root.findall("Video")

    if not items:
        return "No watch history found."

    lines = [f"{'Title':<40} {'Year':<6} {'Watched'}"]
    lines.append("-" * 70)

    for item in items:
        title = item.get("title", "Unknown")
        year = item.get("year", "N/A")
        viewed_at = item.get("viewedAt", "")
        if viewed_at:
            watched = datetime.fromtimestamp(int(viewed_at)).strftime("%Y-%m-%d %H:%M")
        else:
            watched = "Unknown"
        lines.append(f"{title:<40} {year:<6} {watched}")

    return "\n".join(lines)
