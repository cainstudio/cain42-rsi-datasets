# CAIN-42 RSI datasets

Raw, per-seed, per-arm lineage data for CAIN-42 recursive-self-improvement experiments.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

## KSR-86 (`ksr86/`)

10 seeds × 4 arms of the scaled action-synthesis experiment: `confirm.jsonl`, `KSR86_STATISTICS.json`, `preregistration.json`.

## KSR-83 (`ksr83/`)

| file | contents |
|---|---|
| `confirm.jsonl` | 16 seeds × 10 arms, one JSON object per lineage, 6 generations + 3 transfer domains |
| `calibration.json` | 6 calibration seeds with per-event oracle procedure tables (16 procedures) |
| `primitive_tables.json` | admitted primitive tables exported by deterministic replay (train counts reproduce the sealed record) |
| `preregistration.json` | frozen design, seeds, salt, engine hashes |
| `generational-success.svg` | headline figure |

```python
from loader import lines, by_arm
rows = lines("ksr83/confirm.jsonl")
print(by_arm(rows))
```

Licence: [Apache License 2.0](LICENSE).
