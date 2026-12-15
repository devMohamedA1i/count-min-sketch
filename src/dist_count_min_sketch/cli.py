"""CLI for dist-count-min-sketch."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import CountMinSketch, default_dimensions


def build_parser():
    p = argparse.ArgumentParser(
        prog="dist-count-min-sketch", description="Count frequencies and heavy hitters from stdin."
    )
    p.add_argument("--width", type=int, default=None)
    p.add_argument("--depth", type=int, default=None)
    p.add_argument("--top", type=int, default=10)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    width, depth = (args.width, args.depth) if args.width and args.depth else default_dimensions()
    sketch = CountMinSketch(width=width, depth=depth)
    for line in sys.stdin.read().splitlines():
        if line.strip():
            sketch.add(line.strip())
    result = {
        "width": sketch.width,
        "depth": sketch.depth,
        "total": sketch.total,
        "heavy_hitters": sketch.heavy_hitters(args.top),
        "error_bound": sketch.error_bound(),
    }
    print(
        json.dumps(result, indent=2)
        if args.json
        else f"total={sketch.total} top={result['heavy_hitters'][:3]}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
