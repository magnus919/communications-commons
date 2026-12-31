"""Estimate hours from usable energy and simultaneous average loads."""
import argparse
import json
import math


def estimate(wh, loads, reserve):
    if not loads or not all(math.isfinite(x) and x > 0 for x in [wh, *loads]):
        raise ValueError("use positive finite watt-hours and watts")
    if not 0 <= reserve < 100:
        raise ValueError("reserve must be from 0 to less than 100 percent")
    watts = sum(loads)
    hours = wh * (1 - reserve / 100) / watts
    if not math.isfinite(hours) or hours <= 0:
        raise ValueError("estimate outside supported range")
    return {"average_watts": watts, "reserve_percent": reserve,
            "estimated_hours": hours, "limit": "Estimate only. Verify under actual load."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wh", type=float, required=True, help="usable Wh before reserve")
    parser.add_argument("--watts", type=float, nargs="+", required=True, help="average W per load")
    parser.add_argument("--reserve", type=float, required=True, help="percent held back")
    args = parser.parse_args()
    try:
        print(json.dumps(estimate(args.wh, args.watts, args.reserve), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
