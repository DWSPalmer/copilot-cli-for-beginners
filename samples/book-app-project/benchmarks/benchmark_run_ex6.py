from timeit import timeit

from books import Book


def _build_books(size: int = 5000):
    return [Book(title=f"title-{i}", author="author", year=2000 + (i % 20)) for i in range(size)]


def legacy_find_book_by_title(books, title: str):
    for book in books:
        if book.title.lower() == title.lower():
            return book
    return None


def optimized_find_book_by_title(books, title: str):
    query = title.lower()
    for book in books:
        if book.title.lower() == query:
            return book
    return None


def legacy_remove_book(books, title: str):
    book = legacy_find_book_by_title(books, title)
    if book:
        books.remove(book)
        return True
    return False


def optimized_remove_book(books, title: str):
    query = title.lower()
    for index, book in enumerate(books):
        if book.title.lower() == query:
            books.pop(index)
            return True
    return False


def _run_find_benchmark(iterations: int = 5000):
    books = _build_books()
    target = "title-4999"

    legacy_s = timeit(lambda: legacy_find_book_by_title(books, target), number=iterations)
    optimized_s = timeit(lambda: optimized_find_book_by_title(books, target), number=iterations)
    return legacy_s, optimized_s


def _run_remove_benchmark(iterations: int = 500):
    target = "title-4999"

    def legacy_once():
        books = _build_books()
        legacy_remove_book(books, target)

    def optimized_once():
        books = _build_books()
        optimized_remove_book(books, target)

    legacy_s = timeit(legacy_once, number=iterations)
    optimized_s = timeit(optimized_once, number=iterations)
    return legacy_s, optimized_s


def _pct_improvement(before_s: float, after_s: float) -> float:
    return ((before_s - after_s) / before_s) * 100 if before_s else 0.0


def main():
    find_before, find_after = _run_find_benchmark()
    remove_before, remove_after = _run_remove_benchmark()

    print("[benchmark] find_book_by_title")
    print(f"before_s={find_before:.6f} after_s={find_after:.6f} improvement_pct={_pct_improvement(find_before, find_after):.2f}")

    print("[benchmark] remove_book")
    print(f"before_s={remove_before:.6f} after_s={remove_after:.6f} improvement_pct={_pct_improvement(remove_before, remove_after):.2f}")


if __name__ == "__main__":
    main()
