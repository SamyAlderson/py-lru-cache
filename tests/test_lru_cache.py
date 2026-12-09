from __future__ import annotations

import unittest

from lru_cache import LRUCache

class TestLRUCache(unittest.TestCase):
    def test_eviction_order(self) -> None:
        cache = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        cache.get("a")
        cache.put("c", 3)
        self.assertIn("a", cache)
        self.assertNotIn("b", cache)
        self.assertEqual(cache.keys(), ["a", "c"])

    def test_get_refreshes_recency(self) -> None:
        cache = LRUCache(3)
        for name in "abc":
            cache.put(name, name.upper())
        cache.get("a")
        cache.put("d", "D")
        self.assertNotIn("b", cache)
        self.assertEqual(cache.keys(), ["c", "a", "d"])

    def test_stats_and_peek(self) -> None:
        cache = LRUCache(2)
        cache.put("x", 1)
        self.assertEqual(cache.peek("x"), 1)
        cache.get("x")
        cache.get("missing")
        stats = cache.stats()
        self.assertEqual(stats["hits"], 1)
        self.assertEqual(stats["misses"], 1)
        self.assertAlmostEqual(stats["hit_rate"], 0.5)

    def test_invalid_capacity(self) -> None:
        with self.assertRaises(ValueError):
            LRUCache(0)

if __name__ == '__main__':
    unittest.main()
