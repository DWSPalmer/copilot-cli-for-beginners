# Walk Ex6 Micro-Optimization

## Change Summary

Target path:
- samples/book-app-project/books.py::find_by_author

Optimization:
- Precompute `author.lower()` once per call and reuse it inside the list comprehension.

Why this is safe:
- Behavior remains identical; only repeated lowercase computation is reduced.

## Benchmark Command

```bash
cd samples/book-app-project
. .venv/bin/activate
python benchmarks/benchmark_find_by_author.py
```

## Before/After Result

```text
find_by_author micro-benchmark
baseline mean_ms=43.921 stdev_ms=0.556
optimized mean_ms=28.862 stdev_ms=0.438
delta_ms=15.059
improvement_pct=34.29
```

## Notes

- This is a micro-optimization only; no API or logic behavior changes are intended.
- Keep measurements comparable by using the same machine and command.
