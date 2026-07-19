"""Main application entry point."""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

from plex_client import get_watch_history
from plex_formatter import format_watch_history

# Ensure UTF-8 output on Windows terminals
if sys.stdout.encoding != "utf-8":
    sys.stdout = open(sys.stdout.fileno(), mode="w", encoding="utf-8", buffering=1)  # noqa: WPS515

_DOTENV_PATH = Path(__file__).resolve().parents[2] / ".env"


def app():
    """Main application function."""
    load_dotenv(_DOTENV_PATH)

    url = os.environ.get("PLEX_URL")
    token = os.environ.get("PLEX_TOKEN")
    account_id = os.environ.get("PLEX_ACCOUNT_ID")
    library_section_id = os.environ.get("PLEX_LIBRARY_SECTION_ID")

    if not all([url, token, account_id, library_section_id]):
        raise SystemExit(
            "ERROR: PLEX_URL, PLEX_TOKEN, PLEX_ACCOUNT_ID and PLEX_LIBRARY_SECTION_ID "
            "must be set in .env file."
        )

    assert url and token and account_id and library_section_id

    response = get_watch_history(url, token, account_id, library_section_id)
    print(format_watch_history(response))


if __name__ == "__main__":
    app()
