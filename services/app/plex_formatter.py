"""Format Plex watched movies into structured data."""

import xml.etree.ElementTree as ET
from datetime import datetime


def _extract_year(originally_available_at: str) -> str:
    """Extract the year from an originallyAvailableAt date string.

    Args:
        originally_available_at: Date string in YYYY-MM-DD format from Plex API

    Returns:
        4-digit year string, or empty string if not available
    """
    if originally_available_at:
        return originally_available_at.split("-")[0]
    return ""


def _extract_imdb_id(item: ET.Element) -> str:
    """Extract the IMDb ID from the Guid child elements of a Video element.

    Args:
        item: A <Video> XML element containing <Guid> child elements

    Returns:
        IMDb ID string (e.g. "tt1454029"), or empty string if not found
    """
    for guid in item.findall("Guid"):
        guid_id = guid.get("id", "")
        if guid_id.startswith("imdb://"):
            return guid_id.removeprefix("imdb://")
    return ""


def format_watched_movies(xml_text: str) -> list[dict]:
    """Parse a Plex watched movies XML response into a list of movie records.

    Args:
        xml_text: Raw XML string from the Plex library search API

    Returns:
        List of dicts with keys: title, year, imdb_id, rating, watched_date
    """
    root = ET.fromstring(xml_text)
    items = root.findall("Video")

    movies = []
    for item in items:
        last_viewed_at = item.get("lastViewedAt", "")
        if last_viewed_at:
            viewed_at_dt = datetime.fromtimestamp(int(last_viewed_at))
            watched_date = viewed_at_dt.strftime("%Y-%m-%d")
        else:
            watched_date = ""
        movies.append(
            {
                "title": item.get("title", ""),
                "year": _extract_year(item.get("originallyAvailableAt", "")),
                "imdb_id": _extract_imdb_id(item),
                "rating": item.get("userRating", ""),
                "watched_date": watched_date,
            }
        )

    return movies
