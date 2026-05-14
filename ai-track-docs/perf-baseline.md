# Performance Baseline

## Scope

Exercise 6 baseline for one function in the chosen module:
- Function: samples/book-app-project/utils.py::_parse_publication_year
- Goal: measure baseline only (no optimization changes)

## Benchmark Command

```bash
cd samples/book-app-project
. .venv/bin/activate
python benchmarks/benchmark_utils.py
```

## Baseline Results

Environment:
- Local macOS machine
- Python from samples/book-app-project/.venv

Command output:

```text
valid_year:
	rounds=5, iterations_per_round=200000
	mean_ms=9.050
	stdev_ms=0.029
	min_ms=9.023
	max_ms=9.098

invalid_year:
	rounds=5, iterations_per_round=200000
	mean_ms=109.405
	stdev_ms=1.706
	min_ms=107.908
	max_ms=112.211
```

## Variance Notes

- Run times can vary due to local CPU load, background processes, and Python runtime effects.
- Compare future runs using the same command, environment, and iteration counts.
- The invalid input path is slower because it exercises exception handling.
- Benchmark suppresses console output during the invalid case to avoid print I/O dominating measurements.
