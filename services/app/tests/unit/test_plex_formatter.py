"""Unit tests for plex_formatter.py."""

import xml.etree.ElementTree as ET
from pathlib import Path

from plex_formatter import _extract_imdb_id, _extract_year, format_watched_movies

FIXTURES_DIR = Path(__file__).parent / "fixtures"


def _load_fixture(fixture_file: str) -> str:
    """Read a fixture XML file and return its contents as a string."""
    return (FIXTURES_DIR / fixture_file).read_text(encoding="utf-8")


def _video_element(attrs: dict, guids: list[str] | None = None) -> ET.Element:
    """Build a <Video> ET.Element with optional <Guid> children for unit testing."""
    el = ET.Element("Video", attrib=attrs)
    for guid_id in guids or []:
        ET.SubElement(el, "Guid", attrib={"id": guid_id})
    return el


# --- _extract_year ---


def test_extract_year_valid_date():
    assert _extract_year("2011-08-10") == "2011"


def test_extract_year_empty_string():
    assert _extract_year("") == ""


def test_extract_year_only_year():
    assert _extract_year("1999-01-01") == "1999"


# --- _extract_imdb_id ---


def test_extract_imdb_id_returns_imdb_id():
    el = _video_element({}, guids=["imdb://tt1454029", "tmdb://50014"])
    assert _extract_imdb_id(el) == "tt1454029"


def test_extract_imdb_id_no_guids_returns_empty():
    el = _video_element({})
    assert _extract_imdb_id(el) == ""


def test_extract_imdb_id_no_imdb_guid_returns_empty():
    el = _video_element({}, guids=["tmdb://50014", "tvdb://970"])
    assert _extract_imdb_id(el) == ""


def test_extract_imdb_id_imdb_not_first_guid():
    el = _video_element({}, guids=["tmdb://50014", "imdb://tt9999999"])
    assert _extract_imdb_id(el) == "tt9999999"


# --- format_watched_movies: normal ---


def test_format_watched_movies_returns_list():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    assert isinstance(result, list)
    assert len(result) == 3


def test_format_watched_movies_contains_titles():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    titles = [m["title"] for m in result]
    assert "The Help" in titles
    assert "The Super Mario Bros. Movie" in titles


def test_format_watched_movies_contains_imdb_ids():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    imdb_ids = [m["imdb_id"] for m in result]
    assert "tt1454029" in imdb_ids
    assert "tt6718170" in imdb_ids


def test_format_watched_movies_contains_years():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    years = [m["year"] for m in result]
    assert "2011" in years
    assert "2023" in years


def test_format_watched_movies_contains_watched_dates():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    dates = [m["watched_date"] for m in result]
    assert "2023-10-03" in dates


def test_format_watched_movies_contains_rating():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    the_help = next(m for m in result if m["title"] == "The Help")
    assert the_help["rating"] == "8"


def test_format_watched_movies_special_characters_in_title():
    result = format_watched_movies(_load_fixture("watch_history_normal.xml"))
    titles = [m["title"] for m in result]
    assert "Dungeons & Dragons: Honour Among Thieves" in titles


# --- format_watched_movies: empty ---


def test_format_watched_movies_empty_returns_empty_list():
    result = format_watched_movies(_load_fixture("watch_history_empty.xml"))
    assert result == []


# --- format_watched_movies: edge cases ---


def test_format_watched_movies_missing_year_is_empty_string():
    result = format_watched_movies(_load_fixture("watch_history_edge_cases.xml"))
    movie = next(m for m in result if m["title"] == "Unknown Release Year")
    assert movie["year"] == ""


def test_format_watched_movies_missing_watched_date_is_empty_string():
    result = format_watched_movies(_load_fixture("watch_history_edge_cases.xml"))
    movie = next(m for m in result if m["title"] == "No Watch Date")
    assert movie["watched_date"] == ""


def test_format_watched_movies_missing_imdb_id_is_empty_string():
    result = format_watched_movies(_load_fixture("watch_history_edge_cases.xml"))
    movie = next(m for m in result if m["title"] == "No IMDB ID")
    assert movie["imdb_id"] == ""
