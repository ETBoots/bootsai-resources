"""Tests for the local excavation quantity calculator."""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import quantity  # noqa: E402

QUANTITY_PY = ROOT / "quantity.py"
SAMPLE = ROOT / "sample_areas.csv"

# Example factors for the fictional sample only. Replace them on a real job.
SAMPLE_SWELL = "1.25"
SAMPLE_SHRINK = "0.90"
SAMPLE_TRUCK = "14"


def run_cli(args):
    return subprocess.run(
        [sys.executable, str(QUANTITY_PY), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class VolumeMathTests(unittest.TestCase):
    def test_rectangular_cut_converts_cubic_feet_to_bank_yards(self):
        bank = quantity.bank_cubic_yards(Decimal("90"), Decimal("60"), Decimal("1.5"))
        self.assertEqual(bank, Decimal("300"))

    def test_one_cubic_yard_is_twenty_seven_cubic_feet(self):
        bank = quantity.bank_cubic_yards(Decimal("9"), Decimal("3"), Decimal("1"))
        self.assertEqual(bank, Decimal("1"))

    def test_swell_multiplies_bank_to_loose(self):
        loose = quantity.loose_cubic_yards(Decimal("300"), Decimal("1.25"))
        self.assertEqual(loose, Decimal("375.00"))

    def test_shrink_multiplies_bank_to_compacted(self):
        compacted = quantity.compacted_cubic_yards(Decimal("300"), Decimal("0.90"))
        self.assertEqual(compacted, Decimal("270.00"))

    def test_calculate_area_keeps_swell_and_shrink_separate(self):
        result = quantity.calculate_area(
            "Storage-lot pad",
            Decimal("90"),
            Decimal("60"),
            Decimal("1.5"),
            Decimal("1.25"),
            Decimal("0.90"),
            Decimal("14"),
        )
        self.assertEqual(result["bank_cy"], Decimal("300"))
        self.assertEqual(result["loose_cy"], Decimal("375.00"))
        self.assertEqual(result["compacted_cy"], Decimal("270.00"))
        self.assertEqual(result["loads"], 27)


class LoadRoundingTests(unittest.TestCase):
    def test_exact_division_does_not_add_a_load(self):
        self.assertEqual(quantity.truck_loads(Decimal("30"), Decimal("15")), 2)

    def test_partial_load_rounds_up(self):
        self.assertEqual(quantity.truck_loads(Decimal("375"), Decimal("14")), 27)

    def test_just_over_a_whole_load_rounds_up(self):
        self.assertEqual(quantity.truck_loads(Decimal("15.01"), Decimal("15")), 2)

    def test_zero_loose_yards_need_no_loads(self):
        self.assertEqual(quantity.truck_loads(Decimal("0"), Decimal("14")), 0)


class CsvTotalsTests(unittest.TestCase):
    def test_sample_csv_totals(self):
        raw_rows = quantity.load_csv(str(SAMPLE))
        results = []
        for raw in raw_rows:
            results.append(
                quantity.calculate_area(
                    raw["name"],
                    Decimal(raw["length_ft"]),
                    Decimal(raw["width_ft"]),
                    Decimal(raw["depth_ft"]),
                    Decimal(SAMPLE_SWELL),
                    Decimal(SAMPLE_SHRINK),
                    Decimal(SAMPLE_TRUCK),
                )
            )
        totals = quantity.totals_for(results, Decimal(SAMPLE_TRUCK))
        self.assertEqual([row["name"] for row in results], [
            "Storage-lot pad",
            "Truck apron",
            "Spoil from the ditch",
        ])
        self.assertEqual(results[0]["bank_cy"], Decimal("300"))
        self.assertEqual(results[1]["bank_cy"], Decimal("32"))
        self.assertEqual(results[2]["bank_cy"], Decimal("36"))
        self.assertEqual(totals["bank_cy"], Decimal("368"))
        self.assertEqual(totals["loose_cy"], Decimal("460.00"))
        self.assertEqual(totals["compacted_cy"], Decimal("331.20"))
        self.assertEqual(totals["loads"], 33)
        self.assertEqual(sum(row["loads"] for row in results), 34)

    def test_csv_cli_prints_table_and_totals(self):
        result = run_cli(
            [
                "--csv",
                str(SAMPLE),
                "--swell",
                SAMPLE_SWELL,
                "--shrink",
                SAMPLE_SHRINK,
                "--truck",
                SAMPLE_TRUCK,
            ]
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Storage-lot pad", result.stdout)
        self.assertIn("Truck apron", result.stdout)
        self.assertIn("Spoil from the ditch", result.stdout)
        self.assertIn("TOTAL", result.stdout)
        self.assertIn("368.00", result.stdout)
        self.assertIn("460.00", result.stdout)
        self.assertIn("331.20", result.stdout)
        self.assertIn("Total loads use the combined loose yards.", result.stdout)
        self.assertIn(quantity.REMINDER, result.stdout)
        self.assertEqual(result.stderr, "")


class BadInputTests(unittest.TestCase):
    def test_missing_dimensions(self):
        result = run_cli(["--swell", "1.25", "--shrink", "0.90", "--truck", "14"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing --length, --width, and --depth", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_missing_length_only(self):
        result = run_cli(
            [
                "--width",
                "60",
                "--depth",
                "1.5",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing --length", result.stderr)

    def test_missing_swell(self):
        result = run_cli(
            [
                "--length",
                "90",
                "--width",
                "60",
                "--depth",
                "1.5",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing --swell", result.stderr)

    def test_zero_length(self):
        result = run_cli(
            [
                "--length",
                "0",
                "--width",
                "60",
                "--depth",
                "1.5",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--length must be greater than zero", result.stderr)

    def test_negative_depth(self):
        result = run_cli(
            [
                "--length",
                "90",
                "--width",
                "60",
                "--depth",
                "-1.5",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--depth must be greater than zero", result.stderr)

    def test_zero_truck_capacity(self):
        result = run_cli(
            [
                "--length",
                "90",
                "--width",
                "60",
                "--depth",
                "1.5",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "0",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--truck must be greater than zero", result.stderr)

    def test_negative_swell(self):
        result = run_cli(
            [
                "--length",
                "90",
                "--width",
                "60",
                "--depth",
                "1.5",
                "--swell",
                "-1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--swell must be greater than zero", result.stderr)

    def test_non_numeric_width(self):
        result = run_cli(
            [
                "--length",
                "90",
                "--width",
                "wide",
                "--depth",
                "1.5",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--width must be a number", result.stderr)

    def test_csv_and_dimensions_together(self):
        result = run_cli(
            [
                "--csv",
                str(SAMPLE),
                "--length",
                "90",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Use --csv or --length/--width/--depth, not both.", result.stderr)

    def test_missing_csv_file(self):
        result = run_cli(
            [
                "--csv",
                "/tmp/does-not-exist-quantity-088d.csv",
                "--swell",
                "1.25",
                "--shrink",
                "0.90",
                "--truck",
                "14",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Could not read CSV", result.stderr)

    def test_csv_zero_depth(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text(
                "name,length_ft,width_ft,depth_ft\nPad,90,60,0\n",
                encoding="utf-8",
            )
            result = run_cli(
                [
                    "--csv",
                    str(path),
                    "--swell",
                    "1.25",
                    "--shrink",
                    "0.90",
                    "--truck",
                    "14",
                ]
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV row 2 depth_ft must be greater than zero", result.stderr)

    def test_csv_missing_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("Pad,90,60,1.5\n", encoding="utf-8")
            result = run_cli(
                [
                    "--csv",
                    str(path),
                    "--swell",
                    "1.25",
                    "--shrink",
                    "0.90",
                    "--truck",
                    "14",
                ]
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV header must include", result.stderr)

    def test_empty_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.csv"
            path.write_text("", encoding="utf-8")
            result = run_cli(
                [
                    "--csv",
                    str(path),
                    "--swell",
                    "1.25",
                    "--shrink",
                    "0.90",
                    "--truck",
                    "14",
                ]
            )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV is empty", result.stderr)


class CommandLineTests(unittest.TestCase):
    def test_help_lists_the_main_flags(self):
        result = run_cli(["--help"])
        self.assertEqual(result.returncode, 0)
        self.assertIn("--length", result.stdout)
        self.assertIn("--width", result.stdout)
        self.assertIn("--depth", result.stdout)
        self.assertIn("--swell", result.stdout)
        self.assertIn("--shrink", result.stdout)
        self.assertIn("--truck", result.stdout)
        self.assertIn("--csv", result.stdout)
        self.assertIn("network", result.stdout.lower())

    def test_single_area_worked_example(self):
        result = run_cli(
            [
                "--name",
                "Practice storage-lot pad",
                "--length",
                "90",
                "--width",
                "60",
                "--depth",
                "1.5",
                "--swell",
                SAMPLE_SWELL,
                "--shrink",
                SAMPLE_SHRINK,
                "--truck",
                SAMPLE_TRUCK,
            ]
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Practice storage-lot pad", result.stdout)
        self.assertIn("Bank cubic yards: 300.00", result.stdout)
        self.assertIn("Loose cubic yards (swell factor 1.25): 375.00", result.stdout)
        self.assertIn("Compacted cubic yards (shrink factor 0.90): 270.00", result.stdout)
        self.assertIn("Truck loads (rounded up): 27", result.stdout)
        self.assertIn(quantity.REMINDER, result.stdout)
        self.assertEqual(result.stderr, "")

    def test_source_uses_the_standard_library_only(self):
        source = QUANTITY_PY.read_text(encoding="utf-8")
        modules = set(re.findall(r"^(?:import|from)\s+([A-Za-z0-9_]+)", source, re.M))
        allowed = {
            "__future__",
            "argparse",
            "csv",
            "sys",
            "decimal",
            "pathlib",
        }
        self.assertTrue(modules <= allowed)
        for banned in ("socket", "urllib", "http", "requests", "subprocess", "ftplib"):
            self.assertNotIn(banned, source)


if __name__ == "__main__":
    unittest.main()
