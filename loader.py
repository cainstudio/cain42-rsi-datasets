#!/usr/bin/env python3
"""Minimal loader: no dependencies beyond the standard library."""
import json, statistics
from pathlib import Path

def lines(path):
    return [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]

def by_arm(rows):
    out = {}
    for r in rows:
        out.setdefault(r["arm"], []).append(r["objectives"]["late_success"])
    return {k: {"n": len(v), "mean": statistics.mean(v), "sd": statistics.pstdev(v)} for k, v in out.items()}

if __name__ == "__main__":
    rows = lines(Path(__file__).parent / "ksr83/confirm.jsonl")
    print(json.dumps(by_arm(rows), indent=1))
