# py-lru-cache

A fixed-capacity LRU cache built on an ordered dictionary, with hit and miss counters for observability.

A data structure written in Python — no third-party dependencies, no build magic, just the code and the tests that prove it behaves.

## Highlights

- O(1) get/put with recency tracking
- Deterministic eviction of the least recently used entry
- Built-in hit/miss statistics for tests and metrics

Domain: data-structure. Keywords: `cache`, `lru`, `data-structures`.

## Layout

```text
.
├── lru_cache.py           # implementation
├── demo.py               # runnable example
├── tests/
│   ├── __init__.py
│   └── test_lru_cache.py
├── Makefile
├── CHANGELOG.md
└── .github/workflows/ci.yml
```

## Quick start

```python
from lru_cache import LRUCache

cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")      # makes "a" the most recent
cache.put("c", 3)   # evicts "b"
print(cache.keys()) # ['a', 'c']
```

## API

| Symbol | Description |
| --- | --- |
| `LRUCache(capacity)` | Create a cache with a fixed capacity. |
| `get(key, default=None)` | Read and mark as most recently used. |
| `put(key, value)` | Insert and evict the oldest entry if needed. |
| `stats()` | Return hits, misses and hit rate. |

## Tests

```bash
make test
```

The suite is plain `unittest` for Python and a self-contained assert harness for C. Both run with zero external services, which keeps the build reproducible on a Raspberry Pi.

## Design notes

The cache is not thread-safe; wrap it in a lock when shared between threads. Values can be of any type.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Samy Alderson.
