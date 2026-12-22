"""Offline checks for the public examples, release index, measurements and navigation."""
import ast
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys
import unittest
from unittest.mock import patch

from ava_client import validate
from ava_client.operations import operations

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
from offline_plan import sales_plan
import workspace


class TestHub(unittest.TestCase):
    def test_plan(self):
        plan = sales_plan("sample", "analyst").to_dict()
        self.assertFalse(validate(plan))
        self.assertEqual(plan["response"]["mode"], "context_only")
        self.assertEqual(plan["operations"][0]["limit"], 3)
        self.assertEqual(plan["sources"][0]["table"], "sales")

    def test_workspace_request(self):
        with patch.dict(workspace.os.environ, {"ADB_BASE_URL": "https://workspace.example", "ADB_API_KEY": "fixture"}):
            with patch.object(workspace, "AvaClient") as client:
                session = client.return_value.__enter__.return_value
                session.execute.return_value = {"rows": [[7]]}
                workspace.run()
                session.execute.assert_called_once_with("SELECT 7 AS n", limit=1)
                session.execute.return_value = {"rows": []}
                with self.assertRaises(RuntimeError):
                    workspace.run()

    def test_release_coverage(self):
        doc = (ROOT / "docs/downloads.md").read_text()
        self.assertIn(str(len(operations())) + " registered workspace operations", doc)
        self.assertIn(str(len(operations("context"))) + " ACE operations", doc)
        contract = sum(1 for row in operations().values() if row["scope"] == "preview")
        self.assertIn(str(contract) + " operations with reviewed", doc)
        self.assertNotIn("{{", doc)

    def test_measurements(self):
        samples = json.loads((ROOT / "benchmarks/samples.json").read_text())
        guide = (ROOT / "benchmarks/README.md").read_text()
        self.assertEqual([s["rows"] for s in samples], [100_000, 500_000, 1_000_000])
        for s in samples:
            series = s["samples_ms"]
            self.assertEqual(len(series), 21)
            self.assertTrue(all(math.isfinite(t) and t > 0 for t in series))
            self.assertEqual(statistics.median(series), s["median_ms"])
            self.assertEqual(sorted(series)[19], s["p95_ms"])
            self.assertIn("| {rows:,} | {groups} | {median_ms:.3f} ms | {p95_ms:.3f} ms |".format(**s), guide)

    def test_fixture_matches_readme(self):
        def read_csv(file):
            with (ROOT / "examples/data" / file).open(newline="") as stream:
                return list(csv.DictReader(stream))

        doc = (ROOT / "README.md").read_text()
        history = read_csv("calibrations.csv")
        readings = read_csv("telemetry.csv")
        self.assertEqual(len(readings), 12)
        count = 0
        for row in readings:
            device, ts = row["device_id"], row["ts"]
            if device != "unit-0417" or ts[11:16] not in ("14:10", "14:15"):
                continue
            match = max((c for c in history if c["device_id"] == device and c["applied_at"] <= ts),
                        key=lambda c: c["applied_at"])
            value = float(row["reading"]) - float(match["offset"])
            self.assertIn(f"| {device} | {ts[11:16]} | {row['reading']} | {match['offset']} | {value:.3f} |", doc)
            count += 1
        self.assertEqual(count, 2)

    def test_navigation(self):
        for f in ROOT.rglob("*.md"):
            if any(p.startswith(".") for p in f.relative_to(ROOT).parts):
                continue
            for link in re.findall(r"\]\(([^)]+)\)", f.read_text()):
                if link.startswith("https://"):
                    continue
                name, _, anchor = link.partition("#")
                dest = (f.parent / name).resolve() if name else f
                self.assertTrue(dest.is_relative_to(ROOT) and dest.is_file(), link)
                if anchor:
                    headings = re.findall(r"^#+ (.*)", dest.read_text(), re.M)
                    self.assertIn(anchor, [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings])
        for code in list((ROOT / "examples").glob("*.py")) + [ROOT / "benchmarks/group_by.py"]:
            ast.parse(code.read_text(), feature_version=(3, 9))
