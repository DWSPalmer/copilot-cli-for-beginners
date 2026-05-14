import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from books import BookCollection


def test_contract_find_book_by_title_case_insensitive_exact_match():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    found = collection.find_book_by_title("dUnE")
    not_found = collection.find_book_by_title("dune ")

    assert found is not None
    assert found.title == "Dune"
    # Contract: trailing/leading spaces are not normalized by this boundary.
    assert not_found is None
