import sys
import os
import json
import builtins
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import BookCollection


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path, monkeypatch):
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book():
    collection = BookCollection()
    initial_count = len(collection.books)
    collection.add_book("1984", "George Orwell", 1949)
    assert len(collection.books) == initial_count + 1
    book = collection.find_book_by_title("1984")
    assert book is not None
    assert book.author == "George Orwell"
    assert book.year == 1949
    assert book.read is False

def test_mark_book_as_read():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True

def test_mark_book_as_read_invalid():
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False

def test_remove_book():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None

def test_remove_book_invalid():
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False


def test_add_book_emits_observability_event(capsys):
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert event["op"] == "add_book"
    assert event["status"] == "ok"
    assert isinstance(event["elapsed_ms"], (int, float))
    assert event["total_books"] == 1


def test_add_book_observability_can_be_disabled(monkeypatch, capsys):
    monkeypatch.setenv("BOOK_APP_OBSERVABILITY", "0")
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    assert captured.out.strip() == ""


def test_add_book_observability_enabled_by_env(monkeypatch, capsys):
    monkeypatch.setenv("BOOK_APP_OBSERVABILITY", "true")
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert event["op"] == "add_book"
    assert event["status"] == "ok"


def test_remove_book_not_found_emits_observability_event(capsys):
    collection = BookCollection()

    collection.remove_book("Nope")

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert event["op"] == "remove_book"
    assert event["status"] == "not_found"
    assert isinstance(event["elapsed_ms"], (int, float))


def test_load_books_handles_read_oserror(monkeypatch, capsys):
    def fail_open(*_args, **_kwargs):
        raise OSError("read failure")

    monkeypatch.setattr(books, "open", fail_open, raising=False)

    collection = BookCollection()

    assert collection.books == []
    captured = capsys.readouterr()
    assert "unable to load data.json" in captured.out


def test_load_books_handles_invalid_item_shape(capsys):
    with open(books.DATA_FILE, "w") as f:
        f.write('[{"title": "OnlyTitle"}]')

    collection = BookCollection()

    assert collection.books == []
    captured = capsys.readouterr()
    assert "unable to load data.json" in captured.out


def test_add_book_recovers_after_transient_save_failure(monkeypatch, capsys):
    attempts = {"write_failures": 0}

    def flaky_open(*args, **kwargs):
        mode = args[1] if len(args) > 1 else kwargs.get("mode", "r")
        if "w" in mode and attempts["write_failures"] == 0:
            attempts["write_failures"] += 1
            raise OSError("transient write failure")
        return builtins.open(*args, **kwargs)

    monkeypatch.setattr(books, "open", flaky_open, raising=False)
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert attempts["write_failures"] == 1
    assert event["op"] == "add_book"
    assert event["status"] == "ok"


def test_add_book_handles_persistent_save_failure(monkeypatch, capsys):
    def fail_write_open(*args, **kwargs):
        mode = args[1] if len(args) > 1 else kwargs.get("mode", "r")
        if "w" in mode:
            raise OSError("disk full")
        return builtins.open(*args, **kwargs)

    monkeypatch.setattr(books, "open", fail_write_open, raising=False)
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    lines = [line for line in captured.out.strip().splitlines() if line]
    assert "unable to save data.json" in lines[0]
    event = json.loads(lines[-1])
    assert event["op"] == "add_book"
    assert event["status"] == "persist_failed"


def test_add_book_save_retries_toggle_off_disables_recovery(monkeypatch, capsys):
    attempts = {"write_failures": 0}

    def flaky_open(*args, **kwargs):
        mode = args[1] if len(args) > 1 else kwargs.get("mode", "r")
        if "w" in mode and attempts["write_failures"] == 0:
            attempts["write_failures"] += 1
            raise OSError("transient write failure")
        return builtins.open(*args, **kwargs)

    monkeypatch.setenv("BOOK_APP_SAVE_RETRIES", "0")
    monkeypatch.setattr(books, "open", flaky_open, raising=False)
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    lines = [line for line in captured.out.strip().splitlines() if line]
    event = json.loads(lines[-1])
    assert attempts["write_failures"] == 1
    assert event["status"] == "persist_failed"


def test_add_book_save_retries_toggle_on_allows_recovery(monkeypatch, capsys):
    attempts = {"write_failures": 0}

    def flaky_open(*args, **kwargs):
        mode = args[1] if len(args) > 1 else kwargs.get("mode", "r")
        if "w" in mode and attempts["write_failures"] == 0:
            attempts["write_failures"] += 1
            raise OSError("transient write failure")
        return builtins.open(*args, **kwargs)

    monkeypatch.setenv("BOOK_APP_SAVE_RETRIES", "2")
    monkeypatch.setattr(books, "open", flaky_open, raising=False)
    collection = BookCollection()

    collection.add_book("Dune", "Frank Herbert", 1965)

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert attempts["write_failures"] == 1
    assert event["status"] == "ok"


def test_mark_as_read_rolls_back_on_persist_failure(monkeypatch):
    def fail_write_open(*args, **kwargs):
        mode = args[1] if len(args) > 1 else kwargs.get("mode", "r")
        if "w" in mode:
            raise OSError("disk full")
        return builtins.open(*args, **kwargs)

    monkeypatch.setattr(books, "open", fail_write_open, raising=False)
    collection = BookCollection()
    collection.books = [books.Book(title="Dune", author="Frank Herbert", year=1965, read=False)]

    result = collection.mark_as_read("Dune")

    assert result is False
    assert collection.books[0].read is False


def test_remove_book_rolls_back_on_persist_failure(monkeypatch):
    def fail_write_open(*args, **kwargs):
        mode = args[1] if len(args) > 1 else kwargs.get("mode", "r")
        if "w" in mode:
            raise OSError("disk full")
        return builtins.open(*args, **kwargs)

    monkeypatch.setattr(books, "open", fail_write_open, raising=False)
    collection = BookCollection()
    collection.books = [books.Book(title="Dune", author="Frank Herbert", year=1965, read=False)]

    result = collection.remove_book("Dune")

    assert result is False
    assert len(collection.books) == 1
    assert collection.books[0].title == "Dune"
