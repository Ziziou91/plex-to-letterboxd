"""Unit tests for plex_formatter.py."""

from pathlib import Path
from unittest.mock import MagicMock

from plex_formatter import _extract_year, format_watch_history

FIXTURES_DIR = Path(__file__).parent / "fixtures"


def _mock_response(fixture_file: str) -> MagicMock:
    """Create a mock requests.Response from a fixture XML file."""
    mock = MagicMock()
    mock.text = (FIXTURES_DIR / fixture_file).read_text(encoding="utf-8")
    return mock


# --- _extract_year ---


def test_extract_year_valid_date():
    assert _extract_year("2011-08-10") == "2011"


def test_extract_year_empty_string():
    assert _extract_year("") == "N/A"


def test_extract_year_only_year():
    assert _extract_year("1999-01-01") == "1999"


# --- format_watch_history: normal ---


def test_format_watch_history_returns_header():
    result = format_watch_history(_mock_response("watch_history_normal.xml"))
    assert "Title" in result
    assert "Year" in result
    assert "Watched" in result


def test_format_watch_history_normal_contains_titles():
    result = format_watch_history(_mock_response("watch_history_normal.xml"))
    assert "The Help" in result
    assert "The Super Mario Bros. Movie" in result


def test_format_watch_history_normal_contains_years():
    result = format_watch_history(_mock_response("watch_history_normal.xml"))
    assert "2011" in result
    assert "2023" in result


def test_format_watch_history_normal_contains_watched_dates():
    result = format_watch_history(_mock_response("watch_history_normal.xml"))
    assert "2023-10-01" in result


def test_format_watch_history_special_characters_in_title():
    result = format_watch_history(_mock_response("watch_history_normal.xml"))
    assert "Dungeons & Dragons: Honour Among Thieves" in result


# --- format_watch_history: empty ---


def test_format_watch_history_empty_returns_no_history_message():
    result = format_watch_history(_mock_response("watch_history_empty.xml"))
    assert result == "No watch history found."


# --- format_watch_history: edge cases ---


def test_format_watch_history_missing_year_shows_na():
    result = format_watch_history(_mock_response("watch_history_edge_cases.xml"))
    assert "Unknown Release Year" in result
    assert "N/A" in result


def test_format_watch_history_missing_viewed_at_shows_unknown():
    result = format_watch_history(_mock_response("watch_history_edge_cases.xml"))
    assert "No Watch Date" in result
    assert "Unknown" in result
