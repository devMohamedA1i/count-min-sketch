from collections import Counter

from dist_count_min_sketch import CountMinSketch, default_dimensions
from dist_count_min_sketch.cli import main


def test_estimates_close():
    sketch = CountMinSketch(width=200, depth=5)
    counts = Counter()
    for i in range(500):
        item = f"item-{i % 20}"
        sketch.add(item)
        counts[item] += 1
    for i in range(20):
        item = f"item-{i}"
        assert abs(sketch.estimate(item) - counts[item]) <= sketch.error_bound()


def test_heavy_hitters_and_dimensions():
    width, depth = default_dimensions(0.001, 0.99)
    assert width > 2000 and depth >= 4
    sketch = CountMinSketch(width=100, depth=4)
    for _ in range(50):
        sketch.add("hot")
    for _ in range(5):
        sketch.add("cold")
    top = sketch.heavy_hitters(1)
    assert top[0]["item"] == "hot"
    assert top[0]["estimated"] >= 50


def test_cli(monkeypatch, capsys):
    import io

    monkeypatch.setattr("sys.stdin", io.StringIO("a\na\nb\n"))
    assert main(["--json"]) == 0
    assert '"heavy_hitters"' in capsys.readouterr().out
