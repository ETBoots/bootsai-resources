#!/usr/bin/env python3
"""Contractor bid and markup sheet. Local only.

Reads a CSV of job line items on this computer and prints an itemized
bid summary with category subtotals, overhead, markup, contingency, and
tax on rows marked taxable. It does not use the network.
"""

from __future__ import annotations

import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

CENTS = Decimal("0.01")
HUNDRED = Decimal("100")
REQUIRED_FIELDS = ("item", "category", "quantity", "unit", "unit_cost")
OPTIONAL_FIELDS = ("taxable",)
CSV_FIELDS = REQUIRED_FIELDS + OPTIONAL_FIELDS
KNOWN_CATEGORIES = (
    "labor",
    "equipment",
    "materials",
    "hauling",
    "subcontractor",
)
TRUE_VALUES = {"yes", "true", "1"}
FALSE_VALUES = {"no", "false", "0"}
DEFAULT_TITLE = "Bid summary"
REMINDER = (
    "Arithmetic only. A person must verify all numbers and exclusions. "
    "This is not a bid, a tax ruling, or a substitute for estimator sign-off."
)


class BidSheetError(ValueError):
    """Raised when an input cannot be used for the bid sheet."""


def parse_number(raw: str | None, label: str) -> Decimal:
    if raw is None or str(raw).strip() == "":
        raise BidSheetError(f"Missing {label}.")
    text = str(raw).strip().replace(",", "")
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise BidSheetError(f"{label} must be a number.") from exc
    if not value.is_finite():
        raise BidSheetError(f"{label} must be a number.")
    return value


def parse_non_negative(raw: str | None, label: str) -> Decimal:
    value = parse_number(raw, label)
    if value < 0:
        raise BidSheetError(f"{label} must not be negative.")
    return value


def parse_percent(raw: str | None, label: str) -> Decimal:
    if raw is None or str(raw).strip() == "":
        return Decimal("0")
    return parse_non_negative(raw, label)


def parse_taxable(raw: str | None, label: str) -> bool:
    if raw is None or str(raw).strip() == "":
        return False
    text = str(raw).strip().lower()
    if text in TRUE_VALUES:
        return True
    if text in FALSE_VALUES:
        return False
    raise BidSheetError(
        f"{label} must be yes, no, true, false, 1, or 0."
    )


def money(value: Decimal) -> Decimal:
    return value.quantize(CENTS, rounding=ROUND_HALF_UP)


def format_money(value: Decimal) -> str:
    quantized = money(value)
    sign = "-" if quantized < 0 else ""
    whole, frac = f"{abs(quantized):.2f}".split(".")
    grouped = f"{int(whole):,}"
    return f"{sign}${grouped}.{frac}"


def format_qty(value: Decimal) -> str:
    text = format(value.normalize(), "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def format_percent(value: Decimal) -> str:
    return f"{money(value):.2f}"


def line_cost(quantity: Decimal, unit_cost: Decimal) -> Decimal:
    return money(quantity * unit_cost)


def percent_of(part: Decimal, whole: Decimal) -> Decimal:
    if whole == 0:
        return Decimal("0")
    return (part / whole) * HUNDRED


def load_csv(path: str) -> list[dict[str, str]]:
    csv_path = Path(path)
    try:
        text = csv_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise BidSheetError(f"Could not read CSV: {exc}") from exc
    except UnicodeError as exc:
        raise BidSheetError(f"Could not read CSV: {exc}") from exc

    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        raise BidSheetError("CSV is empty.")

    reader = csv.DictReader(lines)
    if reader.fieldnames is None:
        raise BidSheetError("CSV is missing a header row.")
    headers = [name.strip() for name in reader.fieldnames]
    missing = [field for field in REQUIRED_FIELDS if field not in headers]
    if missing:
        raise BidSheetError(
            "CSV header must include item, category, quantity, unit, and unit_cost."
        )

    rows: list[dict[str, str]] = []
    for index, raw in enumerate(reader, start=2):
        cleaned = {
            (key or "").strip(): (value or "").strip()
            for key, value in raw.items()
            if key
        }
        if not any(cleaned.get(field, "") for field in CSV_FIELDS):
            continue
        item = cleaned.get("item", "")
        category = cleaned.get("category", "")
        unit = cleaned.get("unit", "")
        if not item:
            raise BidSheetError(f"CSV row {index}: missing item.")
        if not category:
            raise BidSheetError(f"CSV row {index}: missing category.")
        if not unit:
            raise BidSheetError(f"CSV row {index}: missing unit.")
        rows.append(
            {
                "item": item,
                "category": category,
                "quantity": cleaned.get("quantity", ""),
                "unit": unit,
                "unit_cost": cleaned.get("unit_cost", ""),
                "taxable": cleaned.get("taxable", ""),
                "row": str(index),
            }
        )
    if not rows:
        raise BidSheetError("CSV has a header but no line items.")
    return rows


def parse_line(raw: dict[str, str]) -> dict[str, Decimal | str | bool]:
    row_label = f"CSV row {raw['row']}"
    quantity = parse_non_negative(raw["quantity"], f"{row_label} quantity")
    unit_cost = parse_non_negative(raw["unit_cost"], f"{row_label} unit_cost")
    taxable = parse_taxable(raw.get("taxable", ""), f"{row_label} taxable")
    category = " ".join(raw["category"].split())
    return {
        "item": " ".join(raw["item"].split()),
        "category": category,
        "category_key": category.lower(),
        "quantity": quantity,
        "unit": " ".join(raw["unit"].split()),
        "unit_cost": unit_cost,
        "line_cost": line_cost(quantity, unit_cost),
        "taxable": taxable,
    }


def category_order(keys: list[str]) -> list[str]:
    known = [name for name in KNOWN_CATEGORIES if name in keys]
    extra = sorted(name for name in keys if name not in KNOWN_CATEGORIES)
    return known + extra


def summarize_categories(
    lines: list[dict[str, Decimal | str | bool]],
) -> list[dict[str, Decimal | str]]:
    totals: dict[str, Decimal] = {}
    labels: dict[str, str] = {}
    for line in lines:
        key = str(line["category_key"])
        totals[key] = totals.get(key, Decimal("0")) + Decimal(line["line_cost"])
        labels.setdefault(key, str(line["category"]))
    direct = sum(totals.values(), Decimal("0"))
    rows = []
    for key in category_order(list(totals)):
        amount = totals[key]
        rows.append(
            {
                "category": labels[key],
                "category_key": key,
                "amount": amount,
                "percent": percent_of(amount, direct),
            }
        )
    return rows


def split_markup_bases(
    direct: Decimal,
    material_direct: Decimal,
    overhead: Decimal,
) -> tuple[Decimal, Decimal]:
    non_material_direct = direct - material_direct
    if direct == 0:
        return Decimal("0.00"), Decimal("0.00")
    material_overhead = money(overhead * material_direct / direct)
    non_material_overhead = overhead - material_overhead
    return (
        material_direct + material_overhead,
        non_material_direct + non_material_overhead,
    )


def calculate_bid(
    lines: list[dict[str, Decimal | str | bool]],
    overhead_pct: Decimal,
    markup_pct: Decimal | None,
    material_markup_pct: Decimal | None,
    non_material_markup_pct: Decimal | None,
    contingency_pct: Decimal,
    tax_rate: Decimal,
) -> dict[str, object]:
    categories = summarize_categories(lines)
    direct = sum((Decimal(line["line_cost"]) for line in lines), Decimal("0"))
    material_direct = sum(
        (
            Decimal(line["line_cost"])
            for line in lines
            if str(line["category_key"]) == "materials"
        ),
        Decimal("0"),
    )
    taxable_direct = sum(
        (
            Decimal(line["line_cost"])
            for line in lines
            if line["taxable"]
        ),
        Decimal("0"),
    )
    overhead = money(direct * overhead_pct / HUNDRED)
    split = material_markup_pct is not None or non_material_markup_pct is not None
    material_markup_amount = Decimal("0.00")
    non_material_markup_amount = Decimal("0.00")
    if split:
        material_rate = material_markup_pct or Decimal("0")
        non_material_rate = non_material_markup_pct or Decimal("0")
        material_base, non_material_base = split_markup_bases(
            direct, material_direct, overhead
        )
        material_markup_amount = money(material_base * material_rate / HUNDRED)
        non_material_markup_amount = money(
            non_material_base * non_material_rate / HUNDRED
        )
        markup = material_markup_amount + non_material_markup_amount
        used_markup_pct = None
    else:
        used_markup_pct = markup_pct if markup_pct is not None else Decimal("0")
        markup = money((direct + overhead) * used_markup_pct / HUNDRED)
        material_rate = None
        non_material_rate = None
    before_contingency = direct + overhead + markup
    contingency = money(before_contingency * contingency_pct / HUNDRED)
    tax = money(taxable_direct * tax_rate / HUNDRED)
    total = before_contingency + contingency + tax
    return {
        "lines": lines,
        "categories": categories,
        "direct": direct,
        "material_direct": material_direct,
        "taxable_direct": taxable_direct,
        "overhead_pct": overhead_pct,
        "overhead": overhead,
        "split_markup": split,
        "markup_pct": used_markup_pct,
        "material_markup_pct": material_rate,
        "non_material_markup_pct": non_material_rate,
        "material_markup": material_markup_amount,
        "non_material_markup": non_material_markup_amount,
        "markup": markup,
        "contingency_pct": contingency_pct,
        "contingency": contingency,
        "tax_rate": tax_rate,
        "tax": tax,
        "total": total,
    }


def render_table(
    headers: tuple[str, ...],
    rows: list[tuple[str, ...]],
    right_align: set[int],
    total_row: tuple[str, ...] | None = None,
) -> list[str]:
    widths = [len(header) for header in headers]
    measured = list(rows)
    if total_row is not None:
        measured.append(total_row)
    for row in measured:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))

    def render(cells: tuple[str, ...]) -> str:
        parts = []
        for index, cell in enumerate(cells):
            if index in right_align:
                parts.append(cell.rjust(widths[index]))
            else:
                parts.append(cell.ljust(widths[index]))
        return "  ".join(parts).rstrip()

    lines = [render(headers), render(tuple("-" * width for width in widths))]
    lines.extend(render(row) for row in rows)
    if total_row is not None:
        lines.append(render(tuple("-" * width for width in widths)))
        lines.append(render(total_row))
    return lines


def markdown_escape(text: str) -> str:
    return text.replace("|", "\\|")


def format_text(result: dict[str, object], title: str) -> str:
    lines_out = [title, ""]
    item_headers = (
        "item",
        "category",
        "quantity",
        "unit",
        "unit_cost",
        "line_cost",
        "taxable",
    )
    item_rows = []
    for line in result["lines"]:
        item_rows.append(
            (
                str(line["item"]),
                str(line["category"]),
                format_qty(Decimal(line["quantity"])),
                str(line["unit"]),
                format_money(Decimal(line["unit_cost"])),
                format_money(Decimal(line["line_cost"])),
                "yes" if line["taxable"] else "no",
            )
        )
    lines_out.extend(render_table(item_headers, item_rows, {2, 4, 5}))
    lines_out.extend(["", "Category subtotals"])
    cat_headers = ("category", "amount", "percent_of_direct")
    cat_rows = []
    for row in result["categories"]:
        cat_rows.append(
            (
                str(row["category"]),
                format_money(Decimal(row["amount"])),
                f"{format_percent(Decimal(row['percent']))}%",
            )
        )
    total_row = (
        "Direct cost",
        format_money(Decimal(result["direct"])),
        "100.00%" if Decimal(result["direct"]) != 0 else "0.00%",
    )
    lines_out.extend(render_table(cat_headers, cat_rows, {1, 2}, total_row))
    lines_out.extend(["", "Rollup"])
    rollup = rollup_rows(result)
    label_width = max(len(label) for label, _amount in rollup)
    amount_width = max(len(amount) for _label, amount in rollup)
    for label, amount in rollup:
        lines_out.append(f"{label.ljust(label_width)}  {amount.rjust(amount_width)}")
    lines_out.extend(
        [
            "",
            "Tax is applied only to rows marked taxable=yes, on those rows' direct line costs.",
            "Use your own overhead, markup, contingency, and tax rate. Sample percents are practice only.",
            REMINDER,
        ]
    )
    return "\n".join(lines_out) + "\n"


def rollup_rows(result: dict[str, object]) -> list[tuple[str, str]]:
    rows = [
        ("Direct Cost", format_money(Decimal(result["direct"]))),
        (
            f"Overhead ({format_percent(Decimal(result['overhead_pct']))}%)",
            format_money(Decimal(result["overhead"])),
        ),
    ]
    if result["split_markup"]:
        rows.append(
            (
                (
                    "Material Markup "
                    f"({format_percent(Decimal(result['material_markup_pct']))}%)"
                ),
                format_money(Decimal(result["material_markup"])),
            )
        )
        rows.append(
            (
                (
                    "Non-material Markup "
                    f"({format_percent(Decimal(result['non_material_markup_pct']))}%)"
                ),
                format_money(Decimal(result["non_material_markup"])),
            )
        )
        rows.append(("Markup", format_money(Decimal(result["markup"]))))
    else:
        rows.append(
            (
                (
                    "Markup "
                    f"({format_percent(Decimal(result['markup_pct']))}% of direct + overhead)"
                ),
                format_money(Decimal(result["markup"])),
            )
        )
    rows.extend(
        [
            (
                f"Contingency ({format_percent(Decimal(result['contingency_pct']))}%)",
                format_money(Decimal(result["contingency"])),
            ),
            (
                f"Tax on Taxable Items ({format_percent(Decimal(result['tax_rate']))}%)",
                format_money(Decimal(result["tax"])),
            ),
            ("Total Bid", format_money(Decimal(result["total"]))),
        ]
    )
    return rows


def format_markdown(result: dict[str, object], title: str) -> str:
    lines_out = [f"# {title}", "", "## Line items", ""]
    lines_out.append(
        "| item | category | quantity | unit | unit_cost | line_cost | taxable |"
    )
    lines_out.append("| --- | --- | ---: | --- | ---: | ---: | --- |")
    for line in result["lines"]:
        lines_out.append(
            "| "
            + " | ".join(
                [
                    markdown_escape(str(line["item"])),
                    markdown_escape(str(line["category"])),
                    format_qty(Decimal(line["quantity"])),
                    markdown_escape(str(line["unit"])),
                    format_money(Decimal(line["unit_cost"])),
                    format_money(Decimal(line["line_cost"])),
                    "yes" if line["taxable"] else "no",
                ]
            )
            + " |"
        )
    lines_out.extend(["", "## Category subtotals", ""])
    lines_out.append("| category | amount | percent of direct |")
    lines_out.append("| --- | ---: | ---: |")
    for row in result["categories"]:
        lines_out.append(
            "| "
            + " | ".join(
                [
                    markdown_escape(str(row["category"])),
                    format_money(Decimal(row["amount"])),
                    f"{format_percent(Decimal(row['percent']))}%",
                ]
            )
            + " |"
        )
    direct_pct = "100.00%" if Decimal(result["direct"]) != 0 else "0.00%"
    lines_out.append(
        f"| Direct cost | {format_money(Decimal(result['direct']))} | {direct_pct} |"
    )
    lines_out.extend(["", "## Rollup", ""])
    lines_out.append("| item | amount |")
    lines_out.append("| --- | ---: |")
    for label, amount in rollup_rows(result):
        lines_out.append(f"| {markdown_escape(label)} | {amount} |")
    lines_out.extend(
        [
            "",
            "Tax is applied only to rows marked taxable=yes, on those rows' direct line costs.",
            "",
            "Use your own overhead, markup, contingency, and tax rate. Sample percents are practice only.",
            "",
            REMINDER,
        ]
    )
    return "\n".join(lines_out) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Turn a CSV of job line items into an itemized bid summary with "
            "category subtotals, overhead, markup, contingency, and tax on "
            "taxable rows. Runs on this computer. Nothing is sent over the network."
        )
    )
    parser.add_argument(
        "csv_path",
        help="CSV of line items with columns item, category, quantity, unit, unit_cost, and optional taxable.",
    )
    parser.add_argument(
        "--overhead",
        metavar="PCT",
        default="0",
        help="Overhead percent of direct cost. Default: 0.",
    )
    parser.add_argument(
        "--markup",
        metavar="PCT",
        default=None,
        help=(
            "Markup percent of direct cost plus overhead. Default: 0. "
            "Do not combine with --material-markup or --non-material-markup."
        ),
    )
    parser.add_argument(
        "--material-markup",
        metavar="PCT",
        default=None,
        help=(
            "Markup percent for the materials category. Use with "
            "--non-material-markup when the shop marks materials separately."
        ),
    )
    parser.add_argument(
        "--non-material-markup",
        metavar="PCT",
        default=None,
        help=(
            "Markup percent for labor, equipment, hauling, subcontractor, "
            "and any category other than materials."
        ),
    )
    parser.add_argument(
        "--contingency",
        metavar="PCT",
        default="0",
        help="Contingency percent of direct cost plus overhead plus markup. Default: 0.",
    )
    parser.add_argument(
        "--tax-rate",
        metavar="PCT",
        default="0",
        help="Tax percent applied only to rows marked taxable=yes. Default: 0.",
    )
    parser.add_argument(
        "--format",
        choices=("text", "markdown"),
        default="text",
        help="Print a plain table or Markdown. Default: text.",
    )
    parser.add_argument(
        "--title",
        metavar="STRING",
        default=DEFAULT_TITLE,
        help="Job label for the printout header. Default: Bid summary.",
    )
    return parser


def resolve_markup_flags(
    args: argparse.Namespace,
) -> tuple[Decimal | None, Decimal | None, Decimal | None]:
    split_used = args.material_markup is not None or args.non_material_markup is not None
    if args.markup is not None and split_used:
        raise BidSheetError(
            "Use --markup or --material-markup/--non-material-markup, not both."
        )
    if split_used:
        material = (
            parse_percent(args.material_markup, "--material-markup")
            if args.material_markup is not None
            else Decimal("0")
        )
        non_material = (
            parse_percent(args.non_material_markup, "--non-material-markup")
            if args.non_material_markup is not None
            else Decimal("0")
        )
        return None, material, non_material
    markup = parse_percent(args.markup, "--markup")
    return markup, None, None


def run(args: argparse.Namespace) -> str:
    overhead_pct = parse_percent(args.overhead, "--overhead")
    contingency_pct = parse_percent(args.contingency, "--contingency")
    tax_rate = parse_percent(args.tax_rate, "--tax-rate")
    markup_pct, material_markup_pct, non_material_markup_pct = resolve_markup_flags(args)
    raw_rows = load_csv(args.csv_path)
    lines = [parse_line(raw) for raw in raw_rows]
    result = calculate_bid(
        lines,
        overhead_pct,
        markup_pct,
        material_markup_pct,
        non_material_markup_pct,
        contingency_pct,
        tax_rate,
    )
    title = " ".join((args.title or DEFAULT_TITLE).split()) or DEFAULT_TITLE
    if args.format == "markdown":
        return format_markdown(result, title)
    return format_text(result, title)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        output = run(args)
    except BidSheetError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
