from __future__ import annotations

from lru_cache import LRUCache

def main() -> None:
    cache = LRUCache(2)
    cache.put("rust", 2010)
    cache.put("go", 2009)
    cache.get("rust")
    cache.put("zig", 2016)
    print(f"keys={cache.keys()}")
    print(f"stats={cache.stats()}")


if __name__ == "__main__":
    main()
