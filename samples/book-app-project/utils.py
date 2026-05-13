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


def get_book_details():
    """Collect and normalize title, author, and publication year from input."""
    title = _require_non_empty_text(input("Enter book title: "), "Title")
    author = _require_non_empty_text(input("Enter author: "), "Author")

    year_input = input("Enter publication year: ").strip()
    year = _parse_publication_year(year_input)

    return title, author, year


def print_books(books):
    """Render a friendly list of books with read/unread status."""
    if not books:
        print("No books in your collection.")
        return

    print("\nYour Books:")
    for index, book in enumerate(books, start=1):
        status = "✅ Read" if book.read else "📖 Unread"
        print(f"{index}. {book.title} by {book.author} ({book.year}) - {status}")
