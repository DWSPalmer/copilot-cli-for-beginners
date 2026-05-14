import sys
import os
import books

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from books import BookCollection


def test_contract_find_by_author_case_insensitive_exact_match(tmp_path, monkeypatch):
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))

    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    matches = collection.find_by_author("fRaNk hErBeRt")
    no_matches = collection.find_by_author(" Frank Herbert ")

    assert len(matches) == 1
    assert matches[0].title == "Dune"
    # Contract: surrounding spaces are not normalized by this boundary.
    assert no_matches == []
