# Feature Toggle (Exercise 13)

## Toggle

Name:
- BOOK_APP_PLAIN_STATUS

Scope:
- Controls only display formatting in samples/book-app-project/utils.py::print_books
- Non-critical behavior change (emoji status labels vs plain text labels)

Default behavior (OFF):
- Uses emoji labels:
  - ✅ Read
  - 📖 Unread

ON behavior:
- Uses plain ASCII labels:
  - Read
  - Unread

Accepted ON values:
- 1
- true
- yes
- on

## Local Usage

OFF (default):

```bash
cd samples/book-app-project
. .venv/bin/activate
python book_app.py list
```

ON:

```bash
cd samples/book-app-project
. .venv/bin/activate
BOOK_APP_PLAIN_STATUS=1 python book_app.py list
```

## Test Coverage

- OFF path test verifies emoji status output
- ON path test verifies plain text output
