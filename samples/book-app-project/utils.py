import json
import os
import time


def print_menu():
    """Print the interactive menu for the terminal app."""
    print("\n📚 Book Collection App")
    print("1. Add a book")
    print("2. List books")
    print("3. Mark book as read")
    print("4. Remove a book")
    print("5. Exit")


def get_user_choice() -> str:
    """Return the trimmed menu option selected by the user."""
    return input("Choose an option (1-5): ").strip()


def _parse_publication_year(year_input: str) -> int:
    """Parse publication year input, falling back to 0 for invalid values."""
    try:
        return int(year_input)
    except ValueError:
        print("Invalid year. Defaulting to 0.")
        return 0


def _require_non_empty_text(value: str, field_name: str) -> str:
    """Require non-empty text for user-provided fields."""
    normalized = value.strip()
    if not normalized:
        raise ValueError(f"{field_name} is required.")
    return normalized


def _log_event(op: str, status: str, elapsed_ms: float, **fields):
    """Emit one structured log record for local debugging."""
    record = {
        "op": op,
        "status": status,
        "elapsed_ms": round(elapsed_ms, 3),
    }
    record.update(fields)
    print(json.dumps(record, sort_keys=True))


def _use_plain_status_labels() -> bool:
    """Return whether plain (ASCII) status labels are enabled."""
    value = os.getenv("BOOK_APP_PLAIN_STATUS", "0").strip().lower()
    return value in {"1", "true", "yes", "on"}


def _format_read_status(is_read: bool, use_plain_status: bool) -> str:
    """Return the display label for read/unread state."""
    if use_plain_status:
        return "Read" if is_read else "Unread"
    return "✅ Read" if is_read else "📖 Unread"


def get_book_details():
    """Collect and normalize title, author, and publication year from input."""
    start = time.perf_counter()
    try:
        title = _require_non_empty_text(input("Enter book title: "), "Title")
        author = _require_non_empty_text(input("Enter author: "), "Author")

        year_input = input("Enter publication year: ").strip()
        year = _parse_publication_year(year_input)

        _log_event(
            op="get_book_details",
            status="ok",
            elapsed_ms=(time.perf_counter() - start) * 1000,
        )
        return title, author, year
    except ValueError as exc:
        _log_event(
            op="get_book_details",
            status="validation_error",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            error=str(exc),
        )
        raise


def print_books(books):
    """Render a friendly list of books with read/unread status."""
    if not books:
        print("No books in your collection.")
        return

    print("\nYour Books:")
    use_plain_status = _use_plain_status_labels()
    for index, book in enumerate(books, start=1):
        status = _format_read_status(book.read, use_plain_status)
        print(f"{index}. {book.title} by {book.author} ({book.year}) - {status}")
