"""Format Plex watch history into a readable string."""

import xml.etree.ElementTree as ET
from datetime import datetime

from requests import Response


def _extract_year(originally_available_at: str) -> str:
    """Extract the year from an originallyAvailableAt date string.

    Args:
        originally_available_at: Date string in YYYY-MM-DD format from Plex API

    Returns:
        4-digit year string, or "N/A" if not available
    """
    if originally_available_at:
        return originally_available_at.split("-")[0]
    return "N/A"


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
        year = _extract_year(item.get("originallyAvailableAt", ""))
        viewed_at = item.get("viewedAt", "")
        if viewed_at:
            watched = datetime.fromtimestamp(int(viewed_at)).strftime("%Y-%m-%d %H:%M")
        else:
            watched = "Unknown"
        lines.append(f"{title:<40} {year:<6} {watched}")

    return "\n".join(lines)
