import json
import os
import time
from dataclasses import dataclass, asdict

from observability import emit_event, is_enabled_toggle

DATA_FILE = "data.json"


def _is_observability_enabled() -> bool:
    return is_enabled_toggle("BOOK_APP_OBSERVABILITY", default="1")


def _save_retries_from_env() -> int:
    raw = os.getenv("BOOK_APP_SAVE_RETRIES", "1").strip()
    try:
        return max(int(raw), 0)
    except ValueError:
        return 1


@dataclass
class Book:
    title: str
    author: str
    year: int
    read: bool = False


class BookCollection:
    def __init__(self):
        self.books: list[Book] = []
        self.load_books()

    def load_books(self):
        """Load books from the JSON file if it exists."""
        try:
            with open(DATA_FILE) as f:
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
        emit_event(
            op=op,
            status=status,
            elapsed_ms=elapsed_ms,
            enabled=_is_observability_enabled(),
            **fields,
        )

    def add_book(self, title: str, author: str, year: int) -> Book:
        start = time.perf_counter()
        book = Book(title=title, author=author, year=year)
        self.books.append(book)
        persisted = self.save_books(retries=_save_retries_from_env())
        self._emit_observability(
            op="add_book",
            status="ok" if persisted else "persist_failed",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            total_books=len(self.books),
        )
        return book

    def list_books(self) -> list[Book]:
        return self.books

    def find_book_by_title(self, title: str) -> Book | None:
        query = title.lower()
        for book in self.books:
            if book.title.lower() == query:
                return book
        return None

    def mark_as_read(self, title: str) -> bool:
        book = self.find_book_by_title(title)
        if book:
            previous_state = book.read
            book.read = True
            persisted = self.save_books(retries=_save_retries_from_env())
            if persisted:
                return True
            book.read = previous_state
            return False
        return False

    def remove_book(self, title: str) -> bool:
        """Remove a book by title."""
        start = time.perf_counter()
        query = title.lower()
        for index, book in enumerate(self.books):
            if book.title.lower() != query:
                continue

            self.books.pop(index)
            persisted = self.save_books(retries=_save_retries_from_env())
            self._emit_observability(
                op="remove_book",
                status="ok" if persisted else "persist_failed",
                elapsed_ms=(time.perf_counter() - start) * 1000,
                total_books=len(self.books),
            )
            if persisted:
                return True

            self.books.insert(index, book)
            return False

        self._emit_observability(
            op="remove_book",
            status="not_found",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            total_books=len(self.books),
        )
        return False

    def find_by_author(self, author: str) -> list[Book]:
        """Find all books by a given author."""
        query = author.lower()
        return [b for b in self.books if b.author.lower() == query]
