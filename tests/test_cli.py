import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CommandLine(unittest.TestCase):
    def run_case(self, script, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-B", "scripts/" + script + ".py", *args],
            cwd=ROOT, capture_output=True, text=True, check=False)
        self.assertEqual(result.returncode, code, result.stderr)
        if code:
            self.assertIn("error:", result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            self.assertFalse(result.stdout)
        else:
            return json.loads(result.stdout)

    def test_audit(self):
        data = self.run_case("audit", "assets/example.json")
        self.assertEqual(data["unknown_tiers"], ["E"])
        self.assertEqual(data["shared"], {"PA": ["handset"], "PC": ["volunteer"]})
        self.run_case("audit", "assets/desk.md", code=2)
        self.run_case("audit", "nonexistent.json", code=2)

    def test_runtime(self):
        args = ["--wh", "60", "--watts", "1.5", "2.5", "--reserve"]
        self.assertEqual(self.run_case("runtime", *args, "20")["estimated_hours"], 12)
        for bad in ("100", "nan", "invalid"):
            self.run_case("runtime", *args, bad, code=2)

    def test_offline_packet(self):
        html = subprocess.check_output(
            [sys.executable, "-B", "scripts/pilot_packet.py"], cwd=ROOT, text=True)
        pages = html.split("<section>")[1:]
        self.assertEqual(len(pages), 10)
        self.assertNotIn("https:", html)
        for index in (1, 5):
            for offset, name in enumerate(("Maple", "Relay", "Replacement", "Distribution table")):
                page = pages[index + offset]
                self.assertIn("<h1>" + name + "</h1>", page)
                self.assertNotIn("hold back", page)
        self.assertIn("6 empty crates", pages[1])
        self.assertIn("8 empty crates", pages[5])
