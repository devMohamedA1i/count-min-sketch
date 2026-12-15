# dist-count-min-sketch

Count-Min Sketch heavy-hitter frequency estimator for high-throughput event streams, with epsilon/delta sizing and error bounds. Built with Python for distributed systems, queues, and resilience, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Exact frequency tables grow with distinct keys. A Count-Min Sketch keeps a fixed `width x depth` table and estimates counts within a proven error bound — plus a tracked candidate set for heavy hitters.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Feed items on stdin:

```bash
printf "a\na\nb\n" | dist-count-min-sketch --json
```

3. Custom dimensions:

```bash
printf "x\ny\nx\n" | dist-count-min-sketch --width 500 --depth 5 --top 5
```

## Architecture

Each item hashes to one cell per row (double hashing from SHA-256); estimate is the row minimum. Width/depth default from epsilon=0.001, delta=0.01 formulas. Heavy hitters come from an auxiliary exact counter over candidates — memory tradeoff documented in the error bound.

## Usage

```python
from dist_count_min_sketch import CountMinSketch

cms = CountMinSketch(width=2000, depth=5)
cms.add("user:42")
print(cms.estimate("user:42"))
```

CLI flags: `--width`, `--depth`, `--top`, and `--json`. Items are read line by line from stdin.

## License

Apache-2.0. See [LICENSE](LICENSE).
