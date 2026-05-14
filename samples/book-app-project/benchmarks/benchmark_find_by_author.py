import time
from statistics import mean, stdev


def baseline_find_by_author(books, author: str):
    return [b for b in books if b["author"].lower() == author.lower()]


def optimized_find_by_author(books, author: str):
    query = author.lower()
    return [b for b in books if b["author"].lower() == query]


def make_books(total: int = 5000):
    books = []
    for i in range(total):
        author = "Frank Herbert" if i % 10 == 0 else f"Author {i % 100}"
        books.append({"title": f"Book {i}", "author": author, "year": 1900 + (i % 100)})
    return books


def benchmark(label: str, fn, books, author: str, rounds: int = 10, loops: int = 200):
    times_ms = []
    for _ in range(rounds):
        start = time.perf_counter()
        for _ in range(loops):
            fn(books, author)
        end = time.perf_counter()
        times_ms.append((end - start) * 1000)

    return {
        "label": label,
        "mean_ms": mean(times_ms),
        "stdev_ms": stdev(times_ms) if len(times_ms) > 1 else 0.0,
        "min_ms": min(times_ms),
        "max_ms": max(times_ms),
    }


def main():
    books = make_books()
    author = "frank herbert"

    baseline = benchmark("baseline", baseline_find_by_author, books, author)
    optimized = benchmark("optimized", optimized_find_by_author, books, author)

    print("find_by_author micro-benchmark")
    print(f"baseline mean_ms={baseline['mean_ms']:.3f} stdev_ms={baseline['stdev_ms']:.3f}")
    print(f"optimized mean_ms={optimized['mean_ms']:.3f} stdev_ms={optimized['stdev_ms']:.3f}")

    delta = baseline["mean_ms"] - optimized["mean_ms"]
    pct = (delta / baseline["mean_ms"] * 100.0) if baseline["mean_ms"] else 0.0
    print(f"delta_ms={delta:.3f}")
    print(f"improvement_pct={pct:.2f}")


if __name__ == "__main__":
    main()
