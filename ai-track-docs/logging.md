# Structured Logging

## Scope

Exercise 9 adds structured logs to one important path:
- Function: samples/book-app-project/utils.py::get_book_details

## Log Format

Each record is emitted as one JSON line with consistent fields:
- op
- status
- elapsed_ms

Additional fields may be included when useful (for example, error during validation).

## Example Output

```json
{"elapsed_ms": 0.123, "op": "get_book_details", "status": "ok"}
{"elapsed_ms": 0.071, "error": "Title is required.", "op": "get_book_details", "status": "validation_error"}
```

## How To View Logs Locally

From the Python sample app directory:

```bash
cd samples/book-app-project
. .venv/bin/activate
python book_app.py add
```

After entering prompts, look for JSON log lines in terminal output.

Optional filtering examples:

```bash
python book_app.py add | grep '"op": "get_book_details"'
python book_app.py add | grep '"status": "validation_error"'
```
