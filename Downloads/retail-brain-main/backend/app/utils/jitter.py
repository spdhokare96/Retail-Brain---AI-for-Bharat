"""Dynamic jitter utilities — makes static data feel alive.

Adds small time-based random variations to numeric values so that
dashboards and stats update visibly on every poll/refresh cycle.
"""

import random
import time
from copy import deepcopy
from typing import Union

# Jitter RNG seeded with current second — changes every tick
def _rng() -> random.Random:
    return random.Random(int(time.time()))


def jitter_value(value: Union[int, float], pct: float = 0.03) -> Union[int, float]:
    """Add ±pct random variation to a numeric value.

    Args:
        value: The base number.
        pct: Maximum variation as fraction (0.03 = ±3%).

    Returns:
        Jittered value, same type as input.
    """
    if value == 0:
        return value
    rng = _rng()
    factor = 1 + rng.uniform(-pct, pct)
    result = value * factor
    return round(result) if isinstance(value, int) else round(result, 2)


def jitter_dict(data: dict, fields: list[str], pct: float = 0.03) -> dict:
    """Apply jitter to specific numeric fields in a dict."""
    out = dict(data)
    for f in fields:
        if f in out and isinstance(out[f], (int, float)):
            out[f] = jitter_value(out[f], pct)
    return out


def jitter_list_field(items: list[dict], field: str, pct: float = 0.03) -> list[dict]:
    """Apply jitter to a specific field across a list of dicts."""
    result = []
    rng = _rng()
    for item in items:
        out = dict(item)
        if field in out and isinstance(out[field], (int, float)):
            factor = 1 + rng.uniform(-pct, pct)
            v = out[field] * factor
            out[field] = round(v) if isinstance(out[field], int) else round(v, 2)
        result.append(out)
    return result


def jitter_nested(data: Union[dict, list], pct: float = 0.02):
    """Recursively jitter ALL numeric values in a nested structure.

    Use sparingly — best for small dicts like KPI summaries.
    """
    rng = _rng()

    def _jit(v):
        if isinstance(v, dict):
            return {k: _jit(val) for k, val in v.items()}
        if isinstance(v, list):
            return [_jit(item) for item in v]
        if isinstance(v, float):
            return round(v * (1 + rng.uniform(-pct, pct)), 2)
        if isinstance(v, int) and not isinstance(v, bool):
            return max(0, round(v * (1 + rng.uniform(-pct, pct))))
        return v

    return _jit(data)
