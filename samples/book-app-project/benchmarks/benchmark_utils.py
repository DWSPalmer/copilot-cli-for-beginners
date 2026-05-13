import os
import sys
import time
import io
from contextlib import redirect_stdout
from statistics import mean, stdev

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils import _parse_publication_year


def run_case(
    label: str,
    value: str,
    iterations: int = 200000,
    rounds: int = 5,
    suppress_output: bool = False,
):
    durations_ms = []

    for _ in range(rounds):
        start = time.perf_counter()
        if suppress_output:
            with redirect_stdout(io.StringIO()):
                for _ in range(iterations):
                    _parse_publication_year(value)
        else:
            for _ in range(iterations):
                _parse_publication_year(value)
        end = time.perf_counter()
        durations_ms.append((end - start) * 1000)

    avg_ms = mean(durations_ms)
    sd_ms = stdev(durations_ms) if len(durations_ms) > 1 else 0.0

    print(f"{label}:")
    print(f"  rounds={rounds}, iterations_per_round={iterations}")
    print(f"  mean_ms={avg_ms:.3f}")
    print(f"  stdev_ms={sd_ms:.3f}")
    print(f"  min_ms={min(durations_ms):.3f}")
    print(f"  max_ms={max(durations_ms):.3f}")
    print()


def main():
    run_case("valid_year", "1999")
    run_case("invalid_year", "not-a-number", suppress_output=True)


if __name__ == "__main__":
    main()
