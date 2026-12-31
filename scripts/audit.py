"""Find declared shared dependencies for one exchange."""
import argparse
import itertools
import json
from pathlib import Path


def unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("duplicate tier")
        data[key] = value
    return data


def audit(data):
    if not isinstance(data, dict) or set(data) - set("PACE"):
        raise ValueError("use a JSON object with P, A, C or E keys")
    paths = {}
    for tier in "PACE":
        values = data.get(tier, [])
        if not isinstance(values, list) or any(
            not isinstance(v, str) or not v.strip() for v in values
        ):
            raise ValueError(f"{tier} needs a list of nonblank dependency labels")
        paths[tier] = {v.strip().casefold() for v in values}
    return {
        "unknown_tiers": [k for k, v in paths.items() if not v],
        "shared": {a + b: sorted(paths[a] & paths[b])
                   for a, b in itertools.combinations(paths, 2)
                   if paths[a] & paths[b]},
        "limit": "Declared labels only. Independence and readiness remain unverified."
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="local JSON using role aliases only")
    args = parser.parse_args()
    try:
        print(json.dumps(audit(json.loads(args.file.read_text(encoding="utf8"),
                                         object_pairs_hook=unique)), indent=2))
    except (OSError, ValueError, RecursionError) as exc:
        parser.error(str(exc))
