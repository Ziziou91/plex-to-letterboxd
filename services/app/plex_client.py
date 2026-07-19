"""http requests to a Plex server and returns the response."""

import sys

import requests


def _get_plex_response(url: str, token: str) -> requests.Response:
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
        print("\n ERROR - connection timed out.\n", file=sys.stderr)
        raise SystemExit(err) from err
    except requests.exceptions.ConnectionError as err:
        print(
            "\n ERROR - could not connect. Check PLEX_URL is correct.\n",
            file=sys.stderr,
        )
        raise SystemExit(err) from err
    except requests.exceptions.HTTPError as err:
        print(f"\n ERROR - please check token '{token}' is correct.\n", file=sys.stderr)
        raise SystemExit(err) from err

    return r


def get_watch_history(
    base_url: str, token: str, account_id: str, library_section_id: str
) -> requests.Response:
    """Return list of media watched by a given user in a library.

    Args:
        base_url: The base URL of the Plex server (e.g. http://192.168.1.1:32400)
        token: The Plex authentication token
        account_id: The account ID to get history for
        library_section_id: The library section ID to get history from

    Returns:
        Response object containing watch history data
    """
    url = (
        f"{base_url.rstrip('/')}/status/sessions/history/all"
        f"?accountId={account_id}&librarySectionID={library_section_id}"
    )
    return _get_plex_response(url, token)
