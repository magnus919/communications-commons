import json
import re
import unittest
from pathlib import Path

from scripts.audit import audit, unique
from scripts.runtime import estimate

ROOT = Path(__file__).resolve().parents[1]


class Tests(unittest.TestCase):
    def test_shared(self):
        result = audit(json.loads((ROOT / "assets/example.json").read_text()))
        self.assertEqual(result["shared"], {"PA": ["handset"], "PC": ["volunteer"]})
        self.assertEqual(result["unknown_tiers"], ["E"])

    def test_alias(self):
        self.assertEqual(audit({"A": [" Site "], "E": ["site"]})["shared"], {"AE": ["site"]})

    def test_invalid(self):
        for value in [[], {"P": "phone"}, {"A": [" "]}, {"Z": []}]:
            with self.assertRaises(ValueError):
                audit(value)
        with self.assertRaises(ValueError):
            json.loads('{"P":[],"P":[]}', object_pairs_hook=unique)

    def test_power(self):
        self.assertEqual(estimate(60, [1.5, 2.5], 20)["estimated_hours"], 12)
        for args in [(0, [1], 0), (1, [], 0), (1, [0], 0), (1, [1], 100),
                     (1, [float("nan")], 20), (1, [1], -1)]:
            with self.assertRaises(ValueError):
                estimate(*args)

    def test_package(self):
        self.assertEqual(list(ROOT.rglob("SKILL.md")), [ROOT / "SKILL.md"])
        seen = set()
        todo = [ROOT / "SKILL.md"]
        while todo:
            path = todo.pop()
            if path in seen:
                continue
            seen.add(path)
            for url in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if ':' in url or url.startswith('#'):
                    continue
                target = (path.parent / url.split('#')[0]).resolve()
                self.assertTrue(target.is_file() and ROOT in target.parents, target)
                if target.suffix == ".md":
                    todo.append(target)
        for folder in ["references", "assets"]:
            self.assertFalse(set((ROOT / folder).glob("*.md")) - seen)
