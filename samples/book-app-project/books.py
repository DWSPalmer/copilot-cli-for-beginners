import json
import os
import time
from dataclasses import dataclass, asdict
from typing import List, Optional

DATA_FILE = "data.json"


def _is_observability_enabled() -> bool:
    raw = os.getenv("BOOK_APP_OBSERVABILITY", "1").strip().lower()
    return raw not in {"0", "false", "off", "no"}


@dataclass
class Book:
    title: str
    author: str
    year: int
    read: bool = False


class BookCollection:
    def __init__(self):
        self.books: List[Book] = []
        self.load_books()

    def load_books(self):
        """Load books from the JSON file if it exists."""
        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.books = [Book(**b) for b in data]
        except FileNotFoundError:
            self.books = []
        except json.JSONDecodeError:
            print("Warning: data.json is corrupted. Starting with empty collection.")
            self.books = []
        except (OSError, TypeError, KeyError):
            print("Warning: unable to load data.json. Starting with empty collection.")
            self.books = []

    def save_books(self, retries: int = 1, delay_s: float = 0.01) -> bool:
        """Save the current book collection to JSON with one lightweight retry."""
        for attempt in range(retries + 1):
            try:
                with open(DATA_FILE, "w") as f:
                    json.dump([asdict(b) for b in self.books], f, indent=2)
                return True
            except OSError:
                if attempt < retries:
                    time.sleep(delay_s)
                    continue
                print("Warning: unable to save data.json. Changes kept in memory only.")
                return False

    def _emit_observability(self, op: str, status: str, elapsed_ms: float, **fields):
        """Emit one structured observability event for write operations."""
        if not _is_observability_enabled():
            return
        event = {
            "op": op,
            "status": status,
            "elapsed_ms": round(elapsed_ms, 3),
        }
        event.update(fields)
        print(json.dumps(event, sort_keys=True))

    def add_book(self, title: str, author: str, year: int) -> Book:
        start = time.perf_counter()
        book = Book(title=title, author=author, year=year)
        self.books.append(book)
        persisted = self.save_books()
        self._emit_observability(
            op="add_book",
            status="ok" if persisted else "persist_failed",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            total_books=len(self.books),
        )
        return book

    def list_books(self) -> List[Book]:
        return self.books

    def find_book_by_title(self, title: str) -> Optional[Book]:
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def mark_as_read(self, title: str) -> bool:
        book = self.find_book_by_title(title)
        if book:
            book.read = True
            self.save_books()
            return True
        return False

    def remove_book(self, title: str) -> bool:
        """Remove a book by title."""
        start = time.perf_counter()
        book = self.find_book_by_title(title)
        if book:
            self.books.remove(book)
            persisted = self.save_books()
            self._emit_observability(
                op="remove_book",
                status="ok" if persisted else "persist_failed",
                elapsed_ms=(time.perf_counter() - start) * 1000,
                total_books=len(self.books),
            )
            return True
        self._emit_observability(
            op="remove_book",
            status="not_found",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            total_books=len(self.books),
        )
        return False

    def find_by_author(self, author: str) -> List[Book]:
        """Find all books by a given author."""
        query = author.lower()
        return [b for b in self.books if b.author.lower() == query]
