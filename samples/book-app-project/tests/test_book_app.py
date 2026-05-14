import json
import os
import sys
from types import SimpleNamespace

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import book_app


class StubCollection:
    def __init__(self):
        self._books = [SimpleNamespace(title="Dune", author="Frank Herbert", year=1965, read=False)]

    def list_books(self):
        return self._books

    def add_book(self, title, author, year):
        self._books.append(SimpleNamespace(title=title, author=author, year=year, read=False))

    def remove_book(self, title):
        for i, book in enumerate(self._books):
            if book.title.lower() == title.lower():
                self._books.pop(i)
                return True
        return False

    def find_by_author(self, author):
        query = author.lower()
        return [b for b in self._books if b.author.lower() == query]


def test_handle_list_emits_cli_event(monkeypatch, capsys):
    monkeypatch.setenv("BOOK_APP_OBSERVABILITY", "1")
    monkeypatch.setattr(book_app, "collection", StubCollection())

    book_app.handle_list()

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert event["op"] == "handle_list"
    assert event["status"] == "ok"
    assert event["result_count"] == 1


def test_main_unknown_command_emits_event(monkeypatch, capsys):
    monkeypatch.setenv("BOOK_APP_OBSERVABILITY", "1")
    monkeypatch.setattr(sys, "argv", ["book_app.py", "wat"])

    book_app.main()

    captured = capsys.readouterr()
    event = json.loads(captured.out.strip().splitlines()[-1])
    assert event["op"] == "main"
    assert event["status"] == "unknown_command"
    assert event["command"] == "wat"
