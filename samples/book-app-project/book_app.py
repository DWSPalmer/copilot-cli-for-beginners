import sys
import time
from books import BookCollection
from observability import emit_event, is_enabled_toggle


# Global collection instance
collection = BookCollection()


def _emit_cli_event(op: str, status: str, elapsed_ms: float, **fields):
    emit_event(
        op=op,
        status=status,
        elapsed_ms=elapsed_ms,
        enabled=is_enabled_toggle("BOOK_APP_OBSERVABILITY", default="1"),
        **fields,
    )


def show_books(books):
    """Display books in a user-friendly format."""
    if not books:
        print("No books found.")
        return

    print("\nYour Book Collection:\n")

    for index, book in enumerate(books, start=1):
        status = "✓" if book.read else " "
        print(f"{index}. [{status}] {book.title} by {book.author} ({book.year})")

    print()


def handle_list():
    start = time.perf_counter()
    books = collection.list_books()
    show_books(books)
    _emit_cli_event(
        op="handle_list",
        status="ok",
        elapsed_ms=(time.perf_counter() - start) * 1000,
        result_count=len(books),
    )


def handle_add():
    start = time.perf_counter()
    print("\nAdd a New Book\n")

    title = input("Title: ").strip()
    author = input("Author: ").strip()
    year_str = input("Year: ").strip()

    try:
        year = int(year_str) if year_str else 0
        collection.add_book(title, author, year)
        print("\nBook added successfully.\n")
        _emit_cli_event(
            op="handle_add",
            status="ok",
            elapsed_ms=(time.perf_counter() - start) * 1000,
        )
    except ValueError as e:
        print(f"\nError: {e}\n")
        _emit_cli_event(
            op="handle_add",
            status="validation_error",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            error=str(e),
        )


def handle_remove():
    start = time.perf_counter()
    print("\nRemove a Book\n")

    title = input("Enter the title of the book to remove: ").strip()
    removed = collection.remove_book(title)

    print("\nBook removed if it existed.\n")
    _emit_cli_event(
        op="handle_remove",
        status="ok" if removed else "not_found",
        elapsed_ms=(time.perf_counter() - start) * 1000,
    )


def handle_find():
    start = time.perf_counter()
    print("\nFind Books by Author\n")

    author = input("Author name: ").strip()
    books = collection.find_by_author(author)

    show_books(books)
    _emit_cli_event(
        op="handle_find",
        status="ok",
        elapsed_ms=(time.perf_counter() - start) * 1000,
        result_count=len(books),
    )


def show_help():
    print("""
Book Collection Helper

Commands:
  list     - Show all books
  add      - Add a new book
  remove   - Remove a book by title
  find     - Find books by author
  help     - Show this help message
""")


def main():
    start = time.perf_counter()
    if len(sys.argv) < 2:
        show_help()
        _emit_cli_event(
            op="main",
            status="help",
            elapsed_ms=(time.perf_counter() - start) * 1000,
        )
        return

    command = sys.argv[1].lower()

    if command == "list":
        handle_list()
    elif command == "add":
        handle_add()
    elif command == "remove":
        handle_remove()
    elif command == "find":
        handle_find()
    elif command == "help":
        show_help()
        _emit_cli_event(
            op="main",
            status="help",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            command=command,
        )
    else:
        print("Unknown command.\n")
        show_help()
        _emit_cli_event(
            op="main",
            status="unknown_command",
            elapsed_ms=(time.perf_counter() - start) * 1000,
            command=command,
        )


if __name__ == "__main__":
    main()
