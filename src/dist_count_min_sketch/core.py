"""Count-Min Sketch frequency estimation with heavy hitters."""

from __future__ import annotations

import hashlib
import math
from collections import Counter


def default_dimensions(error_rate=0.001, confidence=0.99):
    width = math.ceil(math.e / error_rate)
    depth = math.ceil(math.log(1 / (1 - confidence)))
    return width, depth


class CountMinSketch:
    def __init__(self, width=2000, depth=5):
        if width < 1 or depth < 1:
            raise ValueError("width and depth must be positive")
        self.width = int(width)
        self.depth = int(depth)
        self.table = [[0] * self.width for _ in range(self.depth)]
        self.total = 0
        self._candidates = Counter()

    def _positions(self, item):
        digest = hashlib.sha256(str(item).encode()).digest()
        h1 = int.from_bytes(digest[:8], "big")
        h2 = int.from_bytes(digest[8:16], "big") or 1
        return [(h1 + i * h2) % self.width for i in range(self.depth)]

    def add(self, item, count=1):
        for row, pos in enumerate(self._positions(item)):
            self.table[row][pos] += int(count)
        self.total += int(count)
        self._candidates[str(item)] += int(count)

    def estimate(self, item):
        return min(self.table[row][pos] for row, pos in enumerate(self._positions(item)))

    def heavy_hitters(self, k=10):
        ranked = sorted(self._candidates.items(), key=lambda kv: -kv[1])
        return [
            {"item": name, "estimated": self.estimate(name), "tracked": count}
            for name, count in ranked[:k]
        ]

    def error_bound(self):
        return math.ceil(math.e / self.width * self.total)
