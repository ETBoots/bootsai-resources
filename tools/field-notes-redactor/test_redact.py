"""Tests for the local field-notes redactor."""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import redact  # noqa: E402

REDACT_PY = ROOT / "redact.py"
SAMPLE = ROOT / "sample_field_notes.txt"

SAMPLE_TERMS = [
    "Sample Creek Storage",
    "Jordan Hale",
    "Alex Morgan",
    "Practice Lot Grading",
]

SAMPLE_SECRETS = [
    "Sample Creek Storage",
    "Jordan Hale",
    "Alex Morgan",
    "Practice Lot Grading",
    "(865) 555-0142",
    "(865) 555-0198",
    "jordan.hale@samplecreek.example",
    "alex.morgan@practicelot.example",
    "1840 Practice Lot Drive",
    "$42,500",
    "$18/cy",
    "$125.00/hr",
    "$3,200",
    "99-5550100",
]

SAMPLE_KEPT = [
    "Loudon County",
    "180 by 240",
    "220 feet",
    "15-inch",
    "2 feet low",
    "60 feet",
    "county road",
    "Call 811",
    "Friday",
]


def run_cli(args, stdin=None):
    return subprocess.run(
        [sys.executable, str(REDACT_PY), *args],
        input=stdin,
        capture_output=True,
        text=True,
        check=False,
    )


class RedactionTests(unittest.TestCase):
    def test_summary_wording_and_reminder(self):
        summary = redact.format_summary(
            {
                "amounts": 0,
                "phones": 1,
                "emails": 2,
                "ids": 1,
                "addresses": 0,
                "terms": 3,
            }
        )
        self.assertEqual(
            summary,
            "Redacted 0 dollar amounts, 1 phone number, 2 email addresses, "
            "1 ID, 0 street addresses, 3 custom terms.\n"
            "A person still has to read this before pasting it into any AI tool.\n",
        )
        self.assertIn(redact.REMINDER, summary)

    def test_dollar_amounts_and_unit_prices_share_placeholders(self):
        text = (
            "$42,500 and $42500 and $ 42,500 and "
            "$125.00/hr and $125.00 / HR and $18/cy and $18/CY and $3,200."
        )
        redacted, counts = redact.redact(text)
        self.assertEqual(
            redacted,
            "[AMOUNT_1] and [AMOUNT_1] and [AMOUNT_1] and "
            "[AMOUNT_2] and [AMOUNT_2] and [AMOUNT_3] and [AMOUNT_3] and [AMOUNT_4].",
        )
        self.assertEqual(counts["amounts"], 8)
        self.assertNotIn("$", redacted)

    def test_unit_price_does_not_leave_the_unit_behind(self):
        redacted, _ = redact.redact("Rate $125.00/hr for the dozer. Undercut $18/cy if needed.")
        self.assertEqual(redacted, "Rate [AMOUNT_1] for the dozer. Undercut [AMOUNT_2] if needed.")

    def test_large_and_decimal_amounts(self):
        redacted, counts = redact.redact("Bond talk $1,250,000 and a unit of $1,250.50.")
        self.assertEqual(redacted, "Bond talk [AMOUNT_1] and a unit of [AMOUNT_2].")
        self.assertEqual(counts["amounts"], 2)

    def test_phone_formats_for_the_same_number_share_a_placeholder(self):
        text = (
            "(865) 555-0142, 865-555-0142, 865.555.0142, 865 555 0142, "
            "(865)555-0142, +1 865-555-0142, 1-865-555-0142, and (865) 555-0198."
        )
        redacted, counts = redact.redact(text)
        self.assertEqual(
            redacted,
            "[PHONE_1], [PHONE_1], [PHONE_1], [PHONE_1], "
            "[PHONE_1], [PHONE_1], [PHONE_1], and [PHONE_2].",
        )
        self.assertEqual(counts["phones"], 8)
        self.assertEqual(counts["ids"], 0)
        self.assertNotIn("555", redacted)

    def test_emails_are_case_insensitive(self):
        text = "Write Ada@Practice.Example or ada@practice.example today."
        redacted, counts = redact.redact(text)
        self.assertEqual(redacted, "Write [EMAIL_1] or [EMAIL_1] today.")
        self.assertEqual(counts["emails"], 2)

    def test_ssn_and_ein_share_the_id_series(self):
        text = "SSN 900-55-0100 and EIN 99-5550100 and again 900-55-0100."
        redacted, counts = redact.redact(text)
        self.assertEqual(redacted, "SSN [ID_1] and EIN [ID_2] and again [ID_1].")
        self.assertEqual(counts["ids"], 3)
        self.assertNotIn("900-55-0100", redacted)
        self.assertNotIn("99-5550100", redacted)

    def test_dates_section_numbers_and_quantities_stay(self):
        text = (
            "Date 2024-12-18. About 220 feet of 15-inch pipe. "
            "Call 811. Section 31 20 00. Crew of 3."
        )
        redacted, counts = redact.redact(text)
        self.assertEqual(redacted, text)
        self.assertEqual(sum(counts.values()), 0)

    def test_street_addresses_and_abbreviations_share_placeholders(self):
        text = "Meet at 1840 Practice Lot Drive, not 15 N. Main Street or 15 North Main St."
        redacted, counts = redact.redact(text)
        self.assertEqual(
            redacted,
            "Meet at [ADDRESS_1], not [ADDRESS_2] or [ADDRESS_2].",
        )
        self.assertEqual(counts["addresses"], 3)

    def test_common_suffixes(self):
        text = (
            "Shop 90 Industrial Blvd. Yard 500 Sample Creek Pike. "
            "Office 20 Sample Creek Highway and 20 Sample Creek Hwy."
        )
        redacted, counts = redact.redact(text)
        self.assertEqual(
            redacted,
            "Shop [ADDRESS_1]. Yard [ADDRESS_2]. "
            "Office [ADDRESS_3] and [ADDRESS_3].",
        )
        self.assertEqual(counts["addresses"], 4)

    def test_numbered_street_and_route_with_a_house_number(self):
        text = "Haul from 400 4th Street to 4500 Highway 72, same as 4500 Hwy. 72."
        redacted, _ = redact.redact(text)
        self.assertEqual(
            redacted,
            "Haul from [ADDRESS_1] to [ADDRESS_2], same as [ADDRESS_2].",
        )

    def test_highway_in_the_street_name_is_not_cut_off(self):
        redacted, _ = redact.redact("The shop is 12 Highway View Drive.")
        self.assertEqual(redacted, "The shop is [ADDRESS_1].")
        self.assertNotIn("View", redacted)

    def test_field_measurements_are_not_addresses(self):
        text = (
            "North end looks about 2 feet low of the county road. "
            "About 220 feet of 15-inch storm pipe. "
            "Gravel drive about 60 feet from the county road. "
            "Off Highway 72 with no house number."
        )
        redacted, counts = redact.redact(text)
        self.assertEqual(redacted, text)
        self.assertEqual(counts["addresses"], 0)

    def test_custom_terms_are_case_insensitive_and_repeat(self):
        redacted, counts = redact.redact(
            "JORDAN HALE called. jordan hale will send the range.",
            ["Jordan Hale"],
        )
        self.assertEqual(redacted, "[TERM_1] called. [TERM_1] will send the range.")
        self.assertEqual(counts["terms"], 2)

    def test_longest_term_wins(self):
        text = "Sample Creek Storage called. Sample Creek is the short name."
        redacted, counts = redact.redact(text, ["Sample Creek", "Sample Creek Storage"])
        self.assertEqual(redacted, "[TERM_1] called. [TERM_2] is the short name.")
        self.assertEqual(counts["terms"], 2)
        self.assertNotIn("Storage", redacted)

    def test_term_does_not_match_inside_a_longer_word(self):
        redacted, _ = redact.redact(
            "Alex met Alexander. Cedar Fold is not Cedarwood.",
            ["Alex", "Cedar"],
        )
        self.assertEqual(
            redacted,
            "[TERM_1] met Alexander. [TERM_2] Fold is not Cedarwood.",
        )

    def test_term_punctuation_and_flexible_whitespace(self):
        redacted, _ = redact.redact(
            "C&D Grading (north pad) wrote:\nSample   Creek\nStorage",
            ["C&D Grading (north pad)", "Sample Creek Storage"],
        )
        self.assertEqual(redacted, "[TERM_1] wrote:\n[TERM_2]")

    def test_address_wins_when_a_term_covers_the_same_words(self):
        text = "Meet at 1840 Practice Lot Drive today."
        redacted, counts = redact.redact(text, ["1840 Practice Lot Drive", "at 1840 Practice Lot Drive"])
        self.assertEqual(redacted, "Meet at [ADDRESS_1] today.")
        self.assertEqual(counts["addresses"], 1)
        self.assertEqual(counts["terms"], 0)

    def test_mixed_note_numbers_each_category_in_order(self):
        text = (
            "Jordan Hale, 1840 Practice Lot Drive, (865) 555-0142, "
            "jordan.hale@samplecreek.example, EIN 99-5550100, pad $42,500, "
            "undercut $18/cy. Call Jordan Hale at (865) 555-0142."
        )
        redacted, counts = redact.redact(text, ["Jordan Hale"])
        self.assertNotIn("Jordan Hale", redacted)
        self.assertNotIn("1840", redacted)
        self.assertNotIn("555-0142", redacted)
        self.assertNotIn("samplecreek", redacted)
        self.assertNotIn("99-5550100", redacted)
        self.assertNotIn("$", redacted)
        self.assertEqual(redacted.count("[TERM_1]"), 2)
        self.assertEqual(redacted.count("[PHONE_1]"), 2)
        self.assertIn("[ADDRESS_1]", redacted)
        self.assertIn("[EMAIL_1]", redacted)
        self.assertIn("[ID_1]", redacted)
        self.assertIn("[AMOUNT_1]", redacted)
        self.assertIn("[AMOUNT_2]", redacted)
        self.assertEqual(counts["terms"], 2)
        self.assertEqual(counts["phones"], 2)
        self.assertEqual(counts["addresses"], 1)
        self.assertEqual(counts["emails"], 1)
        self.assertEqual(counts["ids"], 1)
        self.assertEqual(counts["amounts"], 2)

    def test_second_pass_does_not_change_placeholders(self):
        once, _ = redact.redact("Call (865) 555-0142 about $18/cy at 1840 Practice Lot Drive.")
        twice, counts = redact.redact(once, ["Practice Lot"])
        self.assertEqual(twice, once)
        self.assertEqual(sum(counts.values()), 0)

    def test_load_terms_skips_comments_blanks_and_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "terms.txt"
            path.write_text(
                "# clients\n\n  \nJordan Hale\n# skip me\n  Sample Creek Storage  \n",
                encoding="utf-8",
            )
            terms = redact.load_terms(["jordan hale", "Alex Morgan"], str(path))
        self.assertEqual(
            terms,
            ["Jordan Hale", "Sample Creek Storage", "Alex Morgan"],
        )

    def test_source_uses_the_standard_library_only(self):
        source = REDACT_PY.read_text(encoding="utf-8")
        modules = set(re.findall(r"^(?:import|from)\s+([A-Za-z0-9_]+)", source, re.M))
        allowed = {"__future__", "argparse", "re", "sys", "pathlib"}
        self.assertTrue(modules <= allowed)
        for banned in ("socket", "urllib", "http", "requests", "subprocess", "ftplib"):
            self.assertNotIn(banned, source)


class CommandLineTests(unittest.TestCase):
    def test_stdin(self):
        result = run_cli(
            ["--term", "Sample Creek Storage"],
            stdin="Job Sample Creek Storage. Call (865) 555-0142.\n",
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Job [TERM_1]. Call [PHONE_1].\n")
        self.assertIn("1 phone number", result.stderr)
        self.assertIn("1 custom term", result.stderr)
        self.assertIn(redact.REMINDER, result.stderr)
        self.assertNotIn("555-0142", result.stderr)

    def test_explicit_stdin_dash(self):
        result = run_cli(["-"], stdin="Email ada@practice.example.\n")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Email [EMAIL_1].\n")

    def test_file_input_and_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "notes.txt"
            dest = Path(tmp) / "redacted.txt"
            source.write_text("Email ada@practice.example about $18/cy.\n", encoding="utf-8")
            result = run_cli([str(source), "--output", str(dest)])
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            written = dest.read_text(encoding="utf-8")
            self.assertEqual(written, "Email [EMAIL_1] about [AMOUNT_1].\n")
            self.assertIn("1 email address", result.stderr)
            self.assertIn("1 dollar amount", result.stderr)
            self.assertIn(redact.REMINDER, result.stderr)

    def test_dry_run_prints_summary_only_and_does_not_write(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "notes.txt"
            dest = Path(tmp) / "redacted.txt"
            dest.write_text("keep me\n", encoding="utf-8")
            source.write_text("Call (865) 555-0142 about $42,500.\n", encoding="utf-8")
            result = run_cli([str(source), "--output", str(dest), "--dry-run"])
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertEqual(dest.read_text(encoding="utf-8"), "keep me\n")
            self.assertIn("1 phone number", result.stderr)
            self.assertIn("1 dollar amount", result.stderr)
            self.assertIn(redact.REMINDER, result.stderr)
            self.assertNotIn("[PHONE_1]", result.stdout)
            self.assertNotIn("555-0142", result.stderr)
            self.assertNotIn("$42,500", result.stderr)
            self.assertNotIn("[AMOUNT_1]", result.stderr)

    def test_term_and_terms_file_together(self):
        with tempfile.TemporaryDirectory() as tmp:
            terms_path = Path(tmp) / "terms.txt"
            terms_path.write_text(
                "# crew\n\nAlex Morgan\nPractice Lot Grading\n",
                encoding="utf-8",
            )
            note = "Alex Morgan at Practice Lot Grading called Jordan Hale.\n"
            result = run_cli(
                ["--terms-file", str(terms_path), "--term", "Jordan Hale"],
                stdin=note,
            )
            self.assertEqual(result.returncode, 0)
            self.assertEqual(
                result.stdout,
                "[TERM_1] at [TERM_2] called [TERM_3].\n",
            )
            self.assertNotIn("Alex Morgan", result.stdout)
            self.assertNotIn("Jordan Hale", result.stdout)
            self.assertNotIn("Practice Lot", result.stdout)

    def test_missing_input_file(self):
        result = run_cli(["/tmp/does-not-exist-field-notes-2340.txt"])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Could not read input", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_missing_terms_file(self):
        result = run_cli(
            ["--terms-file", "/tmp/does-not-exist-terms-2340.txt"],
            stdin="Nothing sensitive here.\n",
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Could not read terms file", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_clean_note_still_prints_the_reminder(self):
        result = run_cli([], stdin="Pad about 180 by 240. Call 811.\n")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Pad about 180 by 240. Call 811.\n")
        self.assertIn("0 dollar amounts", result.stderr)
        self.assertIn(redact.REMINDER, result.stderr)

    def test_sample_field_notes_redacts_every_fictional_sensitive_value(self):
        raw = SAMPLE.read_text(encoding="utf-8")
        for secret in SAMPLE_SECRETS:
            self.assertIn(secret, raw)
        expected, counts = redact.redact(raw, SAMPLE_TERMS)
        args = [str(SAMPLE)]
        for term in SAMPLE_TERMS:
            args.extend(["--term", term])
        result = run_cli(args)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, expected)
        self.assertEqual(result.stderr, redact.format_summary(counts))
        lowered = result.stdout.lower()
        for secret in SAMPLE_SECRETS:
            self.assertNotIn(secret.lower(), lowered)
        for kept in SAMPLE_KEPT:
            self.assertIn(kept, result.stdout)
        for token in (
            "[AMOUNT_1]",
            "[AMOUNT_2]",
            "[PHONE_1]",
            "[PHONE_2]",
            "[EMAIL_1]",
            "[EMAIL_2]",
            "[ID_1]",
            "[ADDRESS_1]",
            "[TERM_1]",
            "[TERM_2]",
        ):
            self.assertIn(token, result.stdout)
        self.assertNotIn("[ID_2]", result.stdout)
        self.assertGreaterEqual(result.stdout.count("[AMOUNT_1]"), 2)
        self.assertGreaterEqual(result.stdout.count("[PHONE_1]"), 2)
        self.assertGreaterEqual(result.stdout.count("[ADDRESS_1]"), 2)
        self.assertGreaterEqual(result.stdout.count("[TERM_1]"), 2)
        for secret in SAMPLE_SECRETS:
            self.assertNotIn(secret, result.stderr)
        self.assertIn(redact.REMINDER, result.stderr)

    def test_sample_dry_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp) / "should-not-be-written.txt"
            args = [str(SAMPLE), "--dry-run", "--output", str(dest)]
            for term in SAMPLE_TERMS:
                args.extend(["--term", term])
            result = run_cli(args)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertFalse(dest.exists())
            self.assertIn("dollar amounts", result.stderr)
            self.assertIn("phone numbers", result.stderr)
            self.assertIn(redact.REMINDER, result.stderr)
            self.assertNotIn("555-0142", result.stderr)
            self.assertNotIn("99-5550100", result.stderr)
            self.assertNotIn("[AMOUNT_1]", result.stderr)


if __name__ == "__main__":
    unittest.main()
