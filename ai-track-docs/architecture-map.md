# Walk Ex1 Architecture Map

## Goal

Map major runtime and support nodes to concrete file paths in this repository.

## Node to File Path Map

| Node | Responsibility | Real file paths |
|---|---|---|
| CLI Entry (Python sample) | Parses command and dispatches handlers | `samples/book-app-project/book_app.py` |
| Domain/Data Layer | In-memory collection, load/save JSON, lookup operations | `samples/book-app-project/books.py` |
| UI/Input Helpers | Prompt handling, validation, structured logs, display formatting | `samples/book-app-project/utils.py` |
| Test Suite (Python sample) | Behavior and failure-path verification | `samples/book-app-project/tests/test_books.py`, `samples/book-app-project/tests/test_utils.py` |
| Local Validation Scripts | Repeatable checks outside CI | `scripts/run-local-tests.sh`, `scripts/run-static-checks.sh` |
| Learning Content Entrypoint | Top-level learning path and chapter navigation | `README.md`, `00-quick-start/README.md`, `03-development-workflows/README.md` |

## Architecture Diagram

```mermaid
flowchart TD
    U[User / Terminal] --> A[samples/book-app-project/book_app.py]
    A --> B[samples/book-app-project/utils.py]
    A --> C[samples/book-app-project/books.py]
    C <--> D[samples/book-app-project/data.json]

    T1[samples/book-app-project/tests/test_books.py] --> C
    T2[samples/book-app-project/tests/test_utils.py] --> B

    S1[scripts/run-local-tests.sh] --> T1
    S1 --> T2
    S2[scripts/run-static-checks.sh] --> A
    S2 --> B
    S2 --> C
```

## Notes

- This map targets the active Python sample app used through Crawl and early Walk.
- The repository also includes JavaScript and C# sample variants for equivalent learning flows.
