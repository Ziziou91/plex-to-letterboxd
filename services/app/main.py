"""Main application entry point."""

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

_DOTENV_PATH = Path(__file__).resolve().parents[2] / ".env"


def get_plex_response(url: str, token: str) -> requests.Response:
    """calls a plex server with a given token and prints the response.

    Args:
        url: The URL to call, including everything except the token
        token: The Plex authentication token

    Returns:
        Response object from the Plex API

    Raises:
        SystemExit: If the connection times out or returns an HTTP error

    """
    try:
        r = requests.get(url, headers={"X-Plex-Token": token.strip()}, timeout=10)
        r.raise_for_status()
    except requests.exceptions.Timeout as err:
        print("\n ERROR - connection timed out.\n")
        raise SystemExit(err) from err
    except requests.exceptions.HTTPError as err:
        print(f"\n ERROR - please check token '{token}' is correct.\n")
        raise SystemExit(err) from err

    return r


def app():
    """Main application function."""

    load_dotenv(_DOTENV_PATH)

    url = os.environ.get("PLEX_URL")
    token = os.environ.get("PLEX_TOKEN")

    if not url or not token:
        raise SystemExit("ERROR: PLEX_URL and PLEX_TOKEN must be set in .env file.")

    print(get_plex_response(url, token))


if __name__ == "__main__":
    app()
