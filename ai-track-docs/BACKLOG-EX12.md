# Backlog (Exercise 12)

## Item 1: Add publication year bounds validation

Why:
- Current parsing accepts any integer, including unrealistic years.

Code links:
- [Year parsing helper](samples/book-app-project/utils.py#L20)
- [Book detail collection path](samples/book-app-project/utils.py#L48)
- [Current tests](samples/book-app-project/tests/test_utils.py#L1)

Acceptance criteria:
- Reject years outside a defined range (for example, 1450..current_year+1) with a clear validation error.
- Add tests for below-min, above-max, and valid boundary values.
- Existing positive-path tests remain green.

## Item 2: Return immutable view from list_books

Why:
- list_books currently returns the internal list directly, allowing accidental external mutation.

Code links:
- [Mutable list return](samples/book-app-project/books.py#L44)
- [Book collection state](samples/book-app-project/books.py#L17)

Acceptance criteria:
- list_books returns a shallow copy (or tuple) so callers cannot mutate internal storage by alias.
- Add/adjust tests proving external append/remove does not alter collection state.
- Existing collection behavior remains unchanged for read-only iteration.

## Item 3: Harden JSON persistence operations

Why:
- File operations do not specify encoding and writes are not atomic.

Code links:
- [JSON load](samples/book-app-project/books.py#L21)
- [JSON save](samples/book-app-project/books.py#L33)

Acceptance criteria:
- Use explicit UTF-8 encoding for reads and writes.
- Save via temporary file + rename to reduce partial-write risk.
- Add tests for successful save/load with non-ASCII characters.

## Item 4: Extend structured logging to data-layer operations

Why:
- Structured logging currently exists for input collection only; core data operations are not logged with consistent fields.

Code links:
- [Existing structured log utility](samples/book-app-project/utils.py#L37)
- [Book add operation](samples/book-app-project/books.py#L38)
- [Book remove operation](samples/book-app-project/books.py#L61)

Acceptance criteria:
- Add structured logs for add/remove/read operations using consistent keys: op, status, elapsed_ms.
- Document log viewing examples in [Logging guide](ai-track-docs/logging.md).
- Add/adjust tests to validate log emission format for at least one data-layer operation.

## Item 5: Build a safe variant of buggy payment sample

Why:
- The buggy payment sample intentionally demonstrates vulnerabilities; a safe counterpart would provide a remediation learning path.

Code links:
- [SQL injection example](samples/buggy-code/python/payment_processor.py#L66)
- [eval injection example](samples/buggy-code/python/payment_processor.py#L91)
- [YAML unsafe load example](samples/buggy-code/python/payment_processor.py#L106)

Acceptance criteria:
- Create a companion safe module (for example, payment_processor_safe.py) with parameterized SQL, no eval, and safe YAML loading.
- Add tests showing exploit payloads fail safely in the secure variant.
- Update chapter docs with a compare/contrast exercise reference.
