"""Tests for the local contractor bid and markup sheet."""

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

import bid_sheet  # noqa: E402

BID_SHEET_PY = ROOT / "bid_sheet.py"
SAMPLE = ROOT / "sample_bid.csv"

# Practice percents for the fictional sample only. Replace them on a real job.
SAMPLE_OVERHEAD = "10"
SAMPLE_MARKUP = "12"
SAMPLE_CONTINGENCY = "5"
SAMPLE_TAX = "7"
SAMPLE_MATERIAL_MARKUP = "8"
SAMPLE_NON_MATERIAL_MARKUP = "15"
SAMPLE_TITLE = "Sample Gravel Pad and Driveway Culvert — Fictional Example"


def run_cli(args):
    return subprocess.run(
        [sys.executable, str(BID_SHEET_PY), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def write_csv(directory: str, body: str) -> Path:
    path = Path(directory) / "bid.csv"
    path.write_text(body, encoding="utf-8")
    return path


def load_sample_lines():
    return [bid_sheet.parse_line(raw) for raw in bid_sheet.load_csv(str(SAMPLE))]


def sample_result(**overrides):
    values = {
        "overhead_pct": Decimal("0"),
        "markup_pct": Decimal("0"),
        "material_markup_pct": None,
        "non_material_markup_pct": None,
        "contingency_pct": Decimal("0"),
        "tax_rate": Decimal("0"),
    }
    values.update(overrides)
    return bid_sheet.calculate_bid(load_sample_lines(), **values)


class ParseTests(unittest.TestCase):
    def test_sample_csv_has_twelve_fictional_rows(self):
        rows = bid_sheet.load_csv(str(SAMPLE))
        self.assertEqual(len(rows), 12)
        self.assertEqual(rows[0]["item"], "Foreman and operator crew")
        self.assertEqual(rows[5]["item"], "Crusher-run")
        self.assertEqual(rows[5]["taxable"], "yes")
        self.assertEqual(rows[-1]["category"], "subcontractor")

    def test_blank_taxable_defaults_to_no(self):
        self.assertFalse(bid_sheet.parse_taxable("", "taxable"))
        self.assertFalse(bid_sheet.parse_taxable(None, "taxable"))

    def test_taxable_accepts_yes_true_and_one(self):
        for raw in ("yes", "YES", "true", "True", "1"):
            self.assertTrue(bid_sheet.parse_taxable(raw, "taxable"))

    def test_taxable_accepts_no_false_and_zero(self):
        for raw in ("no", "NO", "false", "False", "0"):
            self.assertFalse(bid_sheet.parse_taxable(raw, "taxable"))

    def test_line_cost_rounds_to_cents(self):
        self.assertEqual(
            bid_sheet.line_cost(Decimal("3"), Decimal("1.005")),
            Decimal("3.02"),
        )

    def test_missing_taxable_column_defaults_to_no(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(
                tmp,
                "item,category,quantity,unit,unit_cost\n"
                "Crusher-run,materials,10,ton,20.00\n",
            )
            lines = [bid_sheet.parse_line(raw) for raw in bid_sheet.load_csv(str(path))]
        self.assertEqual(len(lines), 1)
        self.assertFalse(lines[0]["taxable"])
        self.assertEqual(lines[0]["line_cost"], Decimal("200.00"))


class CategoryAndRollupTests(unittest.TestCase):
    def test_sample_category_subtotals_and_direct_cost(self):
        result = sample_result()
        amounts = {
            row["category_key"]: row["amount"] for row in result["categories"]
        }
        self.assertEqual(amounts["labor"], Decimal("4744.00"))
        self.assertEqual(amounts["equipment"], Decimal("5224.00"))
        self.assertEqual(amounts["materials"], Decimal("6361.00"))
        self.assertEqual(amounts["hauling"], Decimal("2160.00"))
        self.assertEqual(amounts["subcontractor"], Decimal("850.00"))
        self.assertEqual(result["direct"], Decimal("19339.00"))
        self.assertEqual(result["taxable_direct"], Decimal("6361.00"))
        self.assertEqual(result["total"], Decimal("19339.00"))
        labor_pct = bid_sheet.percent_of(Decimal("4744.00"), Decimal("19339.00"))
        self.assertEqual(
            bid_sheet.format_percent(result["categories"][0]["percent"]),
            bid_sheet.format_percent(labor_pct),
        )

    def test_flat_markup_applies_to_direct_plus_overhead(self):
        result = sample_result(
            overhead_pct=Decimal(SAMPLE_OVERHEAD),
            markup_pct=Decimal(SAMPLE_MARKUP),
            contingency_pct=Decimal(SAMPLE_CONTINGENCY),
            tax_rate=Decimal(SAMPLE_TAX),
        )
        self.assertEqual(result["overhead"], Decimal("1933.90"))
        self.assertEqual(result["markup"], Decimal("2552.75"))
        self.assertEqual(result["contingency"], Decimal("1191.28"))
        self.assertEqual(result["tax"], Decimal("445.27"))
        self.assertEqual(result["total"], Decimal("25462.20"))
        self.assertFalse(result["split_markup"])

    def test_split_markup_separates_materials_from_the_rest(self):
        result = sample_result(
            overhead_pct=Decimal(SAMPLE_OVERHEAD),
            markup_pct=None,
            material_markup_pct=Decimal(SAMPLE_MATERIAL_MARKUP),
            non_material_markup_pct=Decimal(SAMPLE_NON_MATERIAL_MARKUP),
            contingency_pct=Decimal(SAMPLE_CONTINGENCY),
            tax_rate=Decimal(SAMPLE_TAX),
        )
        self.assertTrue(result["split_markup"])
        self.assertEqual(result["overhead"], Decimal("1933.90"))
        material_base, non_material_base = bid_sheet.split_markup_bases(
            Decimal("19339.00"),
            Decimal("6361.00"),
            Decimal("1933.90"),
        )
        expected_material = bid_sheet.money(material_base * Decimal("8") / Decimal("100"))
        expected_non_material = bid_sheet.money(
            non_material_base * Decimal("15") / Decimal("100")
        )
        self.assertEqual(result["material_markup"], expected_material)
        self.assertEqual(result["non_material_markup"], expected_non_material)
        self.assertEqual(result["markup"], expected_material + expected_non_material)
        self.assertEqual(result["tax"], Decimal("445.27"))
        self.assertGreater(result["total"], result["direct"])

    def test_one_split_flag_treats_the_other_as_zero(self):
        result = sample_result(
            markup_pct=None,
            material_markup_pct=Decimal("10"),
            non_material_markup_pct=None,
        )
        self.assertTrue(result["split_markup"])
        self.assertEqual(result["non_material_markup"], Decimal("0.00"))
        self.assertEqual(result["material_markup"], Decimal("636.10"))
        self.assertEqual(result["markup"], Decimal("636.10"))

    def test_overhead_only(self):
        result = sample_result(overhead_pct=Decimal("10"))
        self.assertEqual(result["overhead"], Decimal("1933.90"))
        self.assertEqual(result["markup"], Decimal("0.00"))
        self.assertEqual(result["total"], Decimal("21272.90"))

    def test_contingency_uses_direct_overhead_and_markup(self):
        result = sample_result(
            overhead_pct=Decimal("10"),
            markup_pct=Decimal("0"),
            contingency_pct=Decimal("5"),
        )
        self.assertEqual(result["contingency"], Decimal("1063.65"))
        self.assertEqual(result["total"], Decimal("22336.55"))

    def test_tax_applies_only_to_taxable_rows(self):
        result = sample_result(tax_rate=Decimal("7"))
        self.assertEqual(result["taxable_direct"], Decimal("6361.00"))
        self.assertEqual(result["tax"], Decimal("445.27"))
        self.assertEqual(result["total"], Decimal("19784.27"))

    def test_zero_direct_cost_does_not_divide_by_zero(self):
        lines = [
            bid_sheet.parse_line(
                {
                    "item": "Placeholder",
                    "category": "labor",
                    "quantity": "0",
                    "unit": "hr",
                    "unit_cost": "85.00",
                    "taxable": "no",
                    "row": "2",
                }
            )
        ]
        result = bid_sheet.calculate_bid(
            lines,
            Decimal("10"),
            Decimal("12"),
            None,
            None,
            Decimal("5"),
            Decimal("7"),
        )
        self.assertEqual(result["direct"], Decimal("0"))
        self.assertEqual(result["total"], Decimal("0.00"))
        self.assertEqual(result["categories"][0]["percent"], Decimal("0"))


class OutputTests(unittest.TestCase):
    def test_text_output_lists_items_categories_and_rollup(self):
        result = sample_result(
            overhead_pct=Decimal(SAMPLE_OVERHEAD),
            markup_pct=Decimal(SAMPLE_MARKUP),
            contingency_pct=Decimal(SAMPLE_CONTINGENCY),
            tax_rate=Decimal(SAMPLE_TAX),
        )
        text = bid_sheet.format_text(result, SAMPLE_TITLE)
        self.assertIn(SAMPLE_TITLE, text)
        self.assertIn("Foreman and operator crew", text)
        self.assertIn("Crusher-run", text)
        self.assertIn("Category subtotals", text)
        self.assertIn("labor", text)
        self.assertIn("$4,744.00", text)
        self.assertIn("$19,339.00", text)
        self.assertIn("Direct Cost", text)
        self.assertIn("Overhead (10.00%)", text)
        self.assertIn("Markup (12.00% of direct + overhead)", text)
        self.assertIn("Contingency (5.00%)", text)
        self.assertIn("Tax on Taxable Items (7.00%)", text)
        self.assertIn("Total Bid", text)
        self.assertIn("$25,462.20", text)
        self.assertIn(bid_sheet.REMINDER, text)

    def test_markdown_output_uses_tables_and_headings(self):
        result = sample_result()
        text = bid_sheet.format_markdown(result, SAMPLE_TITLE)
        self.assertTrue(text.startswith(f"# {SAMPLE_TITLE}\n"))
        self.assertIn("## Line items", text)
        self.assertIn("| item | category | quantity | unit | unit_cost | line_cost | taxable |", text)
        self.assertIn("## Category subtotals", text)
        self.assertIn("## Rollup", text)
        self.assertIn("| Total Bid | $19,339.00 |", text)
        self.assertIn(bid_sheet.REMINDER, text)

    def test_split_markup_text_shows_both_markup_lines(self):
        result = sample_result(
            markup_pct=None,
            material_markup_pct=Decimal("8"),
            non_material_markup_pct=Decimal("15"),
        )
        text = bid_sheet.format_text(result, "Bid summary")
        self.assertIn("Material Markup (8.00%)", text)
        self.assertIn("Non-material Markup (15.00%)", text)
        self.assertNotIn("of direct + overhead", text)


class CommandLineTests(unittest.TestCase):
    def test_help_lists_the_main_flags(self):
        result = run_cli(["--help"])
        self.assertEqual(result.returncode, 0)
        self.assertIn("--overhead", result.stdout)
        self.assertIn("--markup", result.stdout)
        self.assertIn("--material-markup", result.stdout)
        self.assertIn("--non-material-markup", result.stdout)
        self.assertIn("--contingency", result.stdout)
        self.assertIn("--tax-rate", result.stdout)
        self.assertIn("--format", result.stdout)
        self.assertIn("--title", result.stdout)
        self.assertIn("network", result.stdout.lower())

    def test_sample_cli_prints_direct_cost_and_reminder(self):
        result = run_cli([str(SAMPLE)])
        self.assertEqual(result.returncode, 0)
        self.assertIn("Bid summary", result.stdout)
        self.assertIn("Crusher-run", result.stdout)
        self.assertIn("$19,339.00", result.stdout)
        self.assertIn("Total Bid", result.stdout)
        self.assertIn(bid_sheet.REMINDER, result.stdout)
        self.assertEqual(result.stderr, "")

    def test_sample_cli_with_practice_percents(self):
        result = run_cli(
            [
                str(SAMPLE),
                "--title",
                SAMPLE_TITLE,
                "--overhead",
                SAMPLE_OVERHEAD,
                "--markup",
                SAMPLE_MARKUP,
                "--contingency",
                SAMPLE_CONTINGENCY,
                "--tax-rate",
                SAMPLE_TAX,
            ]
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn(SAMPLE_TITLE, result.stdout)
        self.assertIn("$1,933.90", result.stdout)
        self.assertIn("$2,552.75", result.stdout)
        self.assertIn("$1,191.28", result.stdout)
        self.assertIn("$445.27", result.stdout)
        self.assertIn("$25,462.20", result.stdout)
        self.assertEqual(result.stderr, "")

    def test_markdown_cli_flag(self):
        result = run_cli([str(SAMPLE), "--format", "markdown", "--title", SAMPLE_TITLE])
        self.assertEqual(result.returncode, 0)
        self.assertIn(f"# {SAMPLE_TITLE}", result.stdout)
        self.assertIn("| Total Bid | $19,339.00 |", result.stdout)
        self.assertIn(bid_sheet.REMINDER, result.stdout)

    def test_split_markup_cli(self):
        result = run_cli(
            [
                str(SAMPLE),
                "--material-markup",
                SAMPLE_MATERIAL_MARKUP,
                "--non-material-markup",
                SAMPLE_NON_MATERIAL_MARKUP,
            ]
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("Material Markup (8.00%)", result.stdout)
        self.assertIn("Non-material Markup (15.00%)", result.stdout)

    def test_source_uses_the_standard_library_only(self):
        source = BID_SHEET_PY.read_text(encoding="utf-8")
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


class BadInputTests(unittest.TestCase):
    def test_missing_csv_path(self):
        result = run_cli([])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("csv_path", result.stderr)

    def test_missing_csv_file(self):
        result = run_cli(["/tmp/does-not-exist-bid-sheet-0203.csv"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Could not read CSV", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_empty_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.csv"
            path.write_text("", encoding="utf-8")
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV is empty", result.stderr)

    def test_missing_header_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(tmp, "item,quantity,unit_cost\nDozer,8,145\n")
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV header must include", result.stderr)

    def test_header_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(tmp, "item,category,quantity,unit,unit_cost,taxable\n")
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV has a header but no line items", result.stderr)

    def test_negative_quantity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(
                tmp,
                "item,category,quantity,unit,unit_cost\nDozer,equipment,-2,hr,145\n",
            )
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV row 2 quantity must not be negative", result.stderr)

    def test_negative_unit_cost(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(
                tmp,
                "item,category,quantity,unit,unit_cost\nDozer,equipment,2,hr,-145\n",
            )
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV row 2 unit_cost must not be negative", result.stderr)

    def test_non_numeric_quantity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(
                tmp,
                "item,category,quantity,unit,unit_cost\nDozer,equipment,many,hr,145\n",
            )
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV row 2 quantity must be a number", result.stderr)

    def test_bad_taxable_value(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(
                tmp,
                "item,category,quantity,unit,unit_cost,taxable\n"
                "Crusher-run,materials,10,ton,20,maybe\n",
            )
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV row 2 taxable must be yes, no, true, false, 1, or 0", result.stderr)

    def test_missing_item(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_csv(
                tmp,
                "item,category,quantity,unit,unit_cost\n,labor,8,hr,42\n",
            )
            result = run_cli([str(path)])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CSV row 2: missing item", result.stderr)

    def test_negative_overhead(self):
        result = run_cli([str(SAMPLE), "--overhead", "-10"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--overhead must not be negative", result.stderr)

    def test_non_numeric_markup(self):
        result = run_cli([str(SAMPLE), "--markup", "twelve"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--markup must be a number", result.stderr)

    def test_markup_and_split_markup_together(self):
        result = run_cli(
            [
                str(SAMPLE),
                "--markup",
                "12",
                "--material-markup",
                "8",
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(
            "Use --markup or --material-markup/--non-material-markup, not both.",
            result.stderr,
        )

    def test_negative_tax_rate(self):
        result = run_cli([str(SAMPLE), "--tax-rate", "-7"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--tax-rate must not be negative", result.stderr)

    def test_invalid_format_is_rejected(self):
        result = run_cli([str(SAMPLE), "--format", "pdf"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--format", result.stderr)


if __name__ == "__main__":
    unittest.main()
