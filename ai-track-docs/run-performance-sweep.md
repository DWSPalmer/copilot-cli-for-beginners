# Run Ex6 Performance Sweep

## Goal

Deliver two low-risk micro-optimizations with measurable before/after evidence.

## Micro-Win 1: find_book_by_title

Change:
- Precompute lowercase query once before loop.

Why:
- Avoid repeated `title.lower()` conversion inside each loop iteration.

## Micro-Win 2: remove_book

Change:
- Replace two-pass remove (`find` then `remove`) with one-pass indexed scan and `pop`.

Why:
- Avoid second linear traversal through list for removal.

## Benchmark Command

```bash
cd samples/book-app-project
. .venv/bin/activate
PYTHONPATH=. python benchmarks/benchmark_run_ex6.py
```

## Results

- `find_book_by_title`: before `1.061915s`, after `0.655508s`, improvement `38.27%`
- `remove_book`: before `0.819829s`, after `0.676762s`, improvement `17.45%`
