#!/usr/bin/env python3
"""Excavation quantity and truck-load calculator. Local only.

Converts a rectangular cut or fill from feet into bank cubic yards,
applies the swell and shrink factors you supply, and counts truck
loads. It does not use the network.
"""

from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP
from pathlib import Path

CUBIC_FEET_PER_YARD = Decimal("27")
YARD_PLACES = Decimal("0.01")
CSV_FIELDS = ("name", "length_ft", "width_ft", "depth_ft")
REMINDER = (
    "Arithmetic only. A person still checks measurements, soil factors, "
    "and truck capacities. This is not a survey or an engineering calculation."
)


class QuantityError(ValueError):
    """Raised when an input cannot be used for the calculation."""


def parse_number(raw: str | None, label: str) -> Decimal:
    if raw is None or str(raw).strip() == "":
        raise QuantityError(f"Missing {label}.")
    text = str(raw).strip()
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise QuantityError(f"{label} must be a number.") from exc
    if not value.is_finite():
        raise QuantityError(f"{label} must be a number.")
    return value


def parse_positive(raw: str | None, label: str) -> Decimal:
    value = parse_number(raw, label)
    if value <= 0:
        raise QuantityError(f"{label} must be greater than zero.")
    return value


def bank_cubic_yards(length_ft: Decimal, width_ft: Decimal, depth_ft: Decimal) -> Decimal:
    return (length_ft * width_ft * depth_ft) / CUBIC_FEET_PER_YARD


def loose_cubic_yards(bank_cy: Decimal, swell: Decimal) -> Decimal:
    return bank_cy * swell


def compacted_cubic_yards(bank_cy: Decimal, shrink: Decimal) -> Decimal:
    return bank_cy * shrink


def truck_loads(loose_cy: Decimal, truck_lcy: Decimal) -> int:
    if loose_cy == 0:
        return 0
    loads = (loose_cy / truck_lcy).to_integral_value(rounding=ROUND_CEILING)
    return int(loads)


def format_yards(value: Decimal) -> str:
    return f"{value.quantize(YARD_PLACES, rounding=ROUND_HALF_UP):.2f}"


def format_feet(value: Decimal) -> str:
    text = format(value.normalize(), "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def format_factor(value: Decimal) -> str:
    return format(value, "f")


def calculate_area(
    name: str,
    length_ft: Decimal,
    width_ft: Decimal,
    depth_ft: Decimal,
    swell: Decimal,
    shrink: Decimal,
    truck_lcy: Decimal,
) -> dict[str, Decimal | int | str]:
    bank = bank_cubic_yards(length_ft, width_ft, depth_ft)
    loose = loose_cubic_yards(bank, swell)
    compacted = compacted_cubic_yards(bank, shrink)
    return {
        "name": name,
        "length_ft": length_ft,
        "width_ft": width_ft,
        "depth_ft": depth_ft,
        "bank_cy": bank,
        "loose_cy": loose,
        "compacted_cy": compacted,
        "loads": truck_loads(loose, truck_lcy),
    }


def totals_for(rows: list[dict[str, Decimal | int | str]], truck_lcy: Decimal) -> dict[str, Decimal | int]:
    bank = sum((row["bank_cy"] for row in rows), Decimal("0"))
    loose = sum((row["loose_cy"] for row in rows), Decimal("0"))
    compacted = sum((row["compacted_cy"] for row in rows), Decimal("0"))
    return {
        "bank_cy": bank,
        "loose_cy": loose,
        "compacted_cy": compacted,
        "loads": truck_loads(loose, truck_lcy),
    }


def load_csv(path: str) -> list[dict[str, str]]:
    csv_path = Path(path)
    try:
        text = csv_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise QuantityError(f"Could not read CSV: {exc}") from exc
    except UnicodeError as exc:
        raise QuantityError(f"Could not read CSV: {exc}") from exc

    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        raise QuantityError("CSV is empty.")

    reader = csv.DictReader(lines)
    if reader.fieldnames is None:
        raise QuantityError("CSV is missing a header row.")
    headers = [name.strip() for name in reader.fieldnames]
    missing = [field for field in CSV_FIELDS if field not in headers]
    if missing:
        raise QuantityError(
            "CSV header must include name, length_ft, width_ft, and depth_ft."
        )

    rows: list[dict[str, str]] = []
    for index, raw in enumerate(reader, start=2):
        cleaned = {key.strip(): (value or "").strip() for key, value in raw.items() if key}
        if not any(cleaned.get(field, "") for field in CSV_FIELDS):
            continue
        name = cleaned.get("name", "")
        if not name:
            raise QuantityError(f"CSV row {index}: missing name.")
        rows.append(
            {
                "name": name,
                "length_ft": cleaned.get("length_ft", ""),
                "width_ft": cleaned.get("width_ft", ""),
                "depth_ft": cleaned.get("depth_ft", ""),
                "row": str(index),
            }
        )
    if not rows:
        raise QuantityError("CSV has a header but no area rows.")
    return rows


def format_single(
    result: dict[str, Decimal | int | str],
    swell: Decimal,
    shrink: Decimal,
    truck_lcy: Decimal,
) -> str:
    lines = [
        str(result["name"]),
        f"Length: {format_feet(result['length_ft'])} ft",
        f"Width: {format_feet(result['width_ft'])} ft",
        f"Depth: {format_feet(result['depth_ft'])} ft",
        "",
        f"Bank cubic yards: {format_yards(result['bank_cy'])}",
        f"Loose cubic yards (swell factor {format_factor(swell)}): {format_yards(result['loose_cy'])}",
        (
            f"Compacted cubic yards (shrink factor {format_factor(shrink)}): "
            f"{format_yards(result['compacted_cy'])}"
        ),
        f"Truck capacity: {format_factor(truck_lcy)} loose cubic yards",
        f"Truck loads (rounded up): {result['loads']}",
        "",
        "Use your own swell factor, shrink factor, and truck capacity.",
        REMINDER,
    ]
    return "\n".join(lines) + "\n"


def format_table(
    rows: list[dict[str, Decimal | int | str]],
    totals: dict[str, Decimal | int],
    swell: Decimal,
    shrink: Decimal,
    truck_lcy: Decimal,
) -> str:
    headers = (
        "name",
        "length_ft",
        "width_ft",
        "depth_ft",
        "bank_cy",
        "loose_cy",
        "compacted_cy",
        "loads",
    )
    display_rows: list[tuple[str, ...]] = []
    for row in rows:
        display_rows.append(
            (
                str(row["name"]),
                format_yards(row["length_ft"]),
                format_yards(row["width_ft"]),
                format_yards(row["depth_ft"]),
                format_yards(row["bank_cy"]),
                format_yards(row["loose_cy"]),
                format_yards(row["compacted_cy"]),
                str(row["loads"]),
            )
        )
    display_rows.append(
        (
            "TOTAL",
            "",
            "",
            "",
            format_yards(totals["bank_cy"]),
            format_yards(totals["loose_cy"]),
            format_yards(totals["compacted_cy"]),
            str(totals["loads"]),
        )
    )

    widths = [len(header) for header in headers]
    for display in display_rows:
        for index, cell in enumerate(display):
            widths[index] = max(widths[index], len(cell))

    def render(cells: tuple[str, ...]) -> str:
        parts = [cells[0].ljust(widths[0])]
        for index, cell in enumerate(cells[1:], start=1):
            parts.append(cell.rjust(widths[index]))
        return "  ".join(parts)

    lines = [
        render(headers),
        render(tuple("-" * width for width in widths)),
    ]
    for display in display_rows[:-1]:
        lines.append(render(display))
    lines.append(render(tuple("-" * width for width in widths)))
    lines.append(render(display_rows[-1]))
    lines.extend(
        [
            "",
            f"Swell factor: {format_factor(swell)} (bank to loose)",
            f"Shrink factor: {format_factor(shrink)} (bank to compacted)",
            f"Truck capacity: {format_factor(truck_lcy)} loose cubic yards",
            "Row loads are rounded up for that area. Total loads use the combined loose yards.",
            "Use your own swell factor, shrink factor, and truck capacity.",
            REMINDER,
        ]
    )
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Convert a rectangular excavation or fill into bank, loose, and "
            "compacted cubic yards, then count truck loads. Runs on this "
            "computer. Nothing is sent over the network."
        )
    )
    parser.add_argument("--length", metavar="FT", help="Length of the area in feet.")
    parser.add_argument("--width", metavar="FT", help="Width of the area in feet.")
    parser.add_argument("--depth", metavar="FT", help="Depth of cut or fill in feet.")
    parser.add_argument(
        "--name",
        metavar="NAME",
        default="Area",
        help="Label for a single area. Default: Area.",
    )
    parser.add_argument(
        "--csv",
        metavar="PATH",
        help="CSV of areas with columns name, length_ft, width_ft, depth_ft.",
    )
    parser.add_argument(
        "--swell",
        metavar="FACTOR",
        help=(
            "Bank-to-loose multiplier you supply. Example: 1.25 means "
            "1 bank cubic yard becomes 1.25 loose cubic yards. Not a universal soil value."
        ),
    )
    parser.add_argument(
        "--shrink",
        metavar="FACTOR",
        help=(
            "Bank-to-compacted multiplier you supply. Example: 0.90 means "
            "1 bank cubic yard becomes 0.90 compacted cubic yards. Not a universal soil value."
        ),
    )
    parser.add_argument(
        "--truck",
        metavar="LCY",
        help="Truck capacity in loose cubic yards.",
    )
    return parser


def require_shared_factors(args: argparse.Namespace) -> tuple[Decimal, Decimal, Decimal]:
    swell = parse_positive(args.swell, "--swell")
    shrink = parse_positive(args.shrink, "--shrink")
    truck = parse_positive(args.truck, "--truck")
    return swell, shrink, truck


def run_single(args: argparse.Namespace) -> str:
    length = parse_positive(args.length, "--length")
    width = parse_positive(args.width, "--width")
    depth = parse_positive(args.depth, "--depth")
    swell, shrink, truck = require_shared_factors(args)
    name = " ".join((args.name or "Area").split()) or "Area"
    result = calculate_area(name, length, width, depth, swell, shrink, truck)
    return format_single(result, swell, shrink, truck)


def run_csv(args: argparse.Namespace) -> str:
    if args.length is not None or args.width is not None or args.depth is not None:
        raise QuantityError("Use --csv or --length/--width/--depth, not both.")
    swell, shrink, truck = require_shared_factors(args)
    raw_rows = load_csv(args.csv)
    results = []
    for raw in raw_rows:
        row_label = f"CSV row {raw['row']}"
        length = parse_positive(raw["length_ft"], f"{row_label} length_ft")
        width = parse_positive(raw["width_ft"], f"{row_label} width_ft")
        depth = parse_positive(raw["depth_ft"], f"{row_label} depth_ft")
        results.append(
            calculate_area(raw["name"], length, width, depth, swell, shrink, truck)
        )
    totals = totals_for(results, truck)
    return format_table(results, totals, swell, shrink, truck)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.csv:
            output = run_csv(args)
        else:
            if args.length is None and args.width is None and args.depth is None:
                raise QuantityError(
                    "Missing --length, --width, and --depth. Or pass --csv."
                )
            output = run_single(args)
    except QuantityError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
