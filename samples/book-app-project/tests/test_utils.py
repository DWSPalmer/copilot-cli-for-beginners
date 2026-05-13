import sys
import os
import json
from types import SimpleNamespace
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import get_book_details, print_books


def test_get_book_details_keeps_valid_year(monkeypatch):
    values = iter(["The Hobbit", "J.R.R. Tolkien", "1937"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(values))

    title, author, year = get_book_details()

    assert title == "The Hobbit"
    assert author == "J.R.R. Tolkien"
    assert year == 1937


def test_get_book_details_emits_structured_log(monkeypatch, capsys):
    values = iter(["Dune", "Frank Herbert", "1965"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(values))

    get_book_details()

    captured = capsys.readouterr()
    log_line = captured.out.strip().splitlines()[-1]
    record = json.loads(log_line)

    assert record["op"] == "get_book_details"
    assert record["status"] == "ok"
    assert isinstance(record["elapsed_ms"], (int, float))


def test_get_book_details_defaults_invalid_year_to_zero(monkeypatch):
    # Simulate deterministic user input for title, author, and invalid year.
    values = iter(["Dune", "Frank Herbert", "not-a-number"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(values))

    title, author, year = get_book_details()

    assert title == "Dune"
    assert author == "Frank Herbert"
    assert year == 0


def test_get_book_details_raises_for_blank_title(monkeypatch):
    values = iter(["   ", "Frank Herbert", "1965"])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(values))

    with pytest.raises(ValueError, match=r"Title is required\."):
        get_book_details()


def test_print_books_toggle_off_uses_emoji_status(monkeypatch, capsys):
    monkeypatch.delenv("BOOK_APP_PLAIN_STATUS", raising=False)
    books = [SimpleNamespace(title="Dune", author="Frank Herbert", year=1965, read=True)]

    print_books(books)

    captured = capsys.readouterr()
    assert "✅ Read" in captured.out


def test_print_books_toggle_on_uses_plain_status(monkeypatch, capsys):
    monkeypatch.setenv("BOOK_APP_PLAIN_STATUS", "1")
    books = [SimpleNamespace(title="Dune", author="Frank Herbert", year=1965, read=True)]

    print_books(books)

    captured = capsys.readouterr()
    assert "Read" in captured.out
    assert "✅ Read" not in captured.out


def test_print_books_toggle_on_uses_plain_unread_status(monkeypatch, capsys):
    monkeypatch.setenv("BOOK_APP_PLAIN_STATUS", "1")
    books = [SimpleNamespace(title="Dune", author="Frank Herbert", year=1965, read=False)]

    print_books(books)

    captured = capsys.readouterr()
    assert "Unread" in captured.out
    assert "📖 Unread" not in captured.out
