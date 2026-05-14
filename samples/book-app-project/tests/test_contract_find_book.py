import sys
import os
import books

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from books import BookCollection


def test_contract_data_path_isolated(tmp_path, monkeypatch):
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))

    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    assert collection.find_book_by_title("Dune") is not None


def test_contract_find_book_by_title_case_insensitive_exact_match(tmp_path, monkeypatch):
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))

    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    found = collection.find_book_by_title("dUnE")
    not_found = collection.find_book_by_title("dune ")

    assert found is not None
    assert found.title == "Dune"
    # Contract: trailing/leading spaces are not normalized by this boundary.
    assert not_found is None
