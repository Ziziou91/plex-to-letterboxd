"""Main application entry point."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from plex_client import get_watched_movies
from plex_formatter import format_watched_movies

# Ensure UTF-8 output on Windows terminals
if sys.stdout.encoding != "utf-8":
    sys.stdout = open(sys.stdout.fileno(), mode="w", encoding="utf-8", buffering=1)

_DOTENV_PATH = Path(__file__).resolve().parents[2] / ".env"


def app():
    """Main application function."""
    load_dotenv(_DOTENV_PATH)

    url = os.environ.get("PLEX_URL")
    token = os.environ.get("PLEX_TOKEN")
    library_section_id = os.environ.get("PLEX_LIBRARY_SECTION_ID")

    if not all([url, token, library_section_id]):
        raise SystemExit(
            "ERROR: PLEX_URL, PLEX_TOKEN and PLEX_LIBRARY_SECTION_ID "
            "must be set in .env file."
        )

    assert url and token and library_section_id

    response = get_watched_movies(url, token, library_section_id)

    response_xml_path = Path(__file__).resolve().parents[2] / "response.xml"
    response_xml_path.write_text(response.text, encoding="utf-8")
    print(f"Response written to {response_xml_path}")

    print(format_watched_movies(response.text))


if __name__ == "__main__":
    app()
