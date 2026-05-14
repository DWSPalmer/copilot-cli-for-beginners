# Walk Ex13 Feature Toggle

## Toggle

- Name: `BOOK_APP_OBSERVABILITY`
- Scope: controls structured observability event emission in `samples/book-app-project/books.py`

## Behavior

- Default (unset): ON
- ON values: any value except `0`, `false`, `off`, `no`
- OFF values: `0`, `false`, `off`, `no`

## Example

Enable observability (default):

```bash
BOOK_APP_OBSERVABILITY=1 python book_app.py add
```

Disable observability:

```bash
BOOK_APP_OBSERVABILITY=0 python book_app.py add
```

## Test Coverage

Added ON/OFF tests in `samples/book-app-project/tests/test_books.py`:
- disabled path emits no structured event
- enabled path emits expected structured event fields
