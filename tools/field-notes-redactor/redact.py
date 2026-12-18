#!/usr/bin/env python3
"""Redact sensitive details from contractor field notes. Local only.

Reads text on this computer and writes a redacted copy. It does not use
the network.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REMINDER = (
    "A person still has to read this before pasting it into any AI tool."
)

# $42,500, $42500, $125.00/hr, $18/cy. A short /unit stays with the amount.
AMOUNT_RE = re.compile(
    r"(?<!\w)\$(?:[ \t])?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d{1,2})?"
    r"(?:[ \t]*/[ \t]*[A-Za-z]{1,8})?(?!\w)"
)

# (865) 555-0142, 865-555-0142, 865.555.0142, +1 865-555-0142.
PHONE_RE = re.compile(
    r"(?<!\d)(?:\+?1[\s.-])?(?:\(\d{3}\)[\s.-]?|\d{3}[\s.-])"
    r"\d{3}[\s.-]\d{4}(?!\d)"
)

EMAIL_RE = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

# SSN 900-55-0100 and EIN 99-5550100. Undashed 9-digit runs are left alone.
ID_RE = re.compile(r"(?<!\d)(?:\d{3}-\d{2}-\d{4}|\d{2}-\d{7})(?!\d)")

_SUFFIX = (
    "Street|Avenue|Boulevard|Parkway|Highway|Terrace|Circle|Trail|"
    "Drive|Court|Place|Lane|Road|Loop|Pike|Way|"
    "Pkwy|Blvd|Hwy|Ave|Cir|Ter|Trl|Ct|Dr|Ln|Pl|Rd|St"
)
_DIRECTION = "North|South|East|West|NE|NW|SE|SW|N|S|E|W"

# 1840 Practice Lot Drive, 15 N. Main St, 20 Sample Creek Highway.
# The name is non-greedy so the first suffix wins: "400 4th Street to
# 4500 Highway 72" stays two addresses, not one long span.
ADDRESS_RE = re.compile(
    rf"""
    (?<!\w)
    \d{{1,6}}
    (?:
        \s+
        (?:{_DIRECTION})
        \.?
    )?
    (?:
        \s+
        [A-Za-z0-9][A-Za-z0-9'.-]*
    ){{1,4}}?
    \s+
    (?:{_SUFFIX})
    (?!\w)
    """,
    re.IGNORECASE | re.VERBOSE,
)

# 4500 Highway 72, 4500 Hwy 72. A route with no house number is left alone.
HIGHWAY_RE = re.compile(
    r"(?<!\w)\d{1,6}\s+(?:Highway|Hwy)\.?\s+\d{1,4}(?!\d)",
    re.IGNORECASE,
)

DIRECTIONALS = {
    "n": "n",
    "s": "s",
    "e": "e",
    "w": "w",
    "ne": "ne",
    "nw": "nw",
    "se": "se",
    "sw": "sw",
    "north": "n",
    "south": "s",
    "east": "e",
    "west": "w",
}

SUFFIXES = {
    "street": "st",
    "st": "st",
    "avenue": "ave",
    "ave": "ave",
    "road": "rd",
    "rd": "rd",
    "drive": "dr",
    "dr": "dr",
    "lane": "ln",
    "ln": "ln",
    "boulevard": "blvd",
    "blvd": "blvd",
    "court": "ct",
    "ct": "ct",
    "circle": "cir",
    "cir": "cir",
    "place": "pl",
    "pl": "pl",
    "way": "way",
    "trail": "trl",
    "trl": "trl",
    "highway": "hwy",
    "hwy": "hwy",
    "parkway": "pkwy",
    "pkwy": "pkwy",
    "pike": "pike",
    "terrace": "ter",
    "ter": "ter",
    "loop": "loop",
}

# Keeps "60 feet from the county road" from looking like a street address.
STOPWORDS = {
    "a",
    "an",
    "and",
    "at",
    "by",
    "for",
    "from",
    "in",
    "of",
    "on",
    "or",
    "the",
    "to",
    "with",
    "about",
    "near",
    "off",
    "per",
    "than",
    "feet",
    "foot",
    "ft",
    "inch",
    "inches",
}

PLACEHOLDERS = {
    "amounts": "AMOUNT",
    "phones": "PHONE",
    "emails": "EMAIL",
    "ids": "ID",
    "addresses": "ADDRESS",
    "terms": "TERM",
}

SUMMARY_LABELS = (
    ("amounts", "dollar amount", "dollar amounts"),
    ("phones", "phone number", "phone numbers"),
    ("emails", "email address", "email addresses"),
    ("ids", "ID", "IDs"),
    ("addresses", "street address", "street addresses"),
    ("terms", "custom term", "custom terms"),
)


class Span:
    def __init__(self, start: int, end: int, category: str, key: str) -> None:
        self.start = start
        self.end = end
        self.category = category
        self.key = key


def address_tokens(text: str) -> list[str]:
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def address_ok(text: str) -> bool:
    tokens = address_tokens(text)
    if len(tokens) < 2:
        return False
    middle = tokens[1:]
    if middle and middle[-1] in SUFFIXES:
        middle = middle[:-1]
    if len(middle) > 1 and middle[0] in DIRECTIONALS:
        middle = middle[1:]
    if not middle:
        return False
    return not any(token in STOPWORDS for token in middle)


def norm_amount(text: str) -> str:
    return re.sub(r"[\s$,]", "", text).lower()


def norm_phone(text: str) -> str:
    digits = re.sub(r"\D", "", text)
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    return digits


def norm_email(text: str) -> str:
    return text.lower()


def norm_id(text: str) -> str:
    return re.sub(r"\D", "", text)


def norm_address(text: str) -> str:
    tokens = address_tokens(text)
    if not tokens:
        return " ".join(text.lower().split())
    if len(tokens) >= 3 and tokens[1] in {"highway", "hwy"} and tokens[2].isdigit():
        tokens[1] = "hwy"
        return " ".join(tokens)
    if tokens[-1] in SUFFIXES:
        tokens[-1] = SUFFIXES[tokens[-1]]
    if len(tokens) > 2 and tokens[1] in DIRECTIONALS:
        tokens[1] = DIRECTIONALS[tokens[1]]
    return " ".join(tokens)


def normalize_terms(terms: list[str]) -> list[str]:
    cleaned: list[str] = []
    seen: set[str] = set()
    for term in terms:
        collapsed = " ".join(term.split())
        key = collapsed.lower()
        if not key or key in seen:
            continue
        seen.add(key)
        cleaned.append(collapsed)
    return cleaned


def load_terms(inline: list[str] | None, terms_file: str | None) -> list[str]:
    collected: list[str] = []
    if terms_file:
        file_text = Path(terms_file).read_text(encoding="utf-8")
        for line in file_text.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            collected.append(stripped)
    collected.extend(inline or [])
    return normalize_terms(collected)


def _pattern_spans(pattern: re.Pattern[str], text: str, category: str, normalizer) -> list[Span]:
    spans = []
    for match in pattern.finditer(text):
        raw = match.group(0)
        spans.append(Span(match.start(), match.end(), category, normalizer(raw)))
    return spans


def find_addresses(text: str) -> list[Span]:
    spans = []
    for pattern in (ADDRESS_RE, HIGHWAY_RE):
        for match in pattern.finditer(text):
            raw = match.group(0)
            if not address_ok(raw):
                continue
            spans.append(Span(match.start(), match.end(), "addresses", norm_address(raw)))
    return spans


def find_terms(text: str, terms: list[str]) -> list[Span]:
    spans: list[Span] = []
    for term in sorted(terms, key=len, reverse=True):
        parts = term.split()
        if not parts:
            continue
        body = r"\s+".join(re.escape(part) for part in parts)
        pattern = re.compile(rf"(?<!\w){body}(?!\w)", re.IGNORECASE)
        key = " ".join(parts).lower()
        for match in pattern.finditer(text):
            spans.append(Span(match.start(), match.end(), "terms", key))
    return spans


def _overlaps(left: Span, right: Span) -> bool:
    return left.start < right.end and right.start < left.end


def resolve_structural(spans: list[Span]) -> list[Span]:
    ordered = sorted(spans, key=lambda span: (span.start, span.start - span.end))
    accepted: list[Span] = []
    occupied_until = -1
    for span in ordered:
        if span.start < occupied_until:
            continue
        accepted.append(span)
        occupied_until = span.end
    return accepted


def resolve_longest(spans: list[Span]) -> list[Span]:
    ordered = sorted(spans, key=lambda span: (span.start - span.end, span.start))
    accepted: list[Span] = []
    for span in ordered:
        if any(_overlaps(span, kept) for kept in accepted):
            continue
        accepted.append(span)
    accepted.sort(key=lambda span: span.start)
    return accepted


def drop_overlaps(spans: list[Span], blockers: list[Span]) -> list[Span]:
    return [span for span in spans if not any(_overlaps(span, block) for block in blockers)]


def redact(text: str, terms: list[str] | None = None) -> tuple[str, dict[str, int]]:
    """Return redacted text and a count of replacements in each category."""
    term_list = normalize_terms(terms or [])
    structural = resolve_structural(
        _pattern_spans(AMOUNT_RE, text, "amounts", norm_amount)
        + _pattern_spans(PHONE_RE, text, "phones", norm_phone)
        + _pattern_spans(EMAIL_RE, text, "emails", norm_email)
        + _pattern_spans(ID_RE, text, "ids", norm_id)
        + find_addresses(text)
    )
    custom = resolve_longest(drop_overlaps(find_terms(text, term_list), structural))
    spans = sorted(structural + custom, key=lambda span: (span.start, span.end))

    counts = {key: 0 for key in PLACEHOLDERS}
    assigned: dict[tuple[str, str], str] = {}
    next_number = {key: 1 for key in PLACEHOLDERS}
    pieces: list[str] = []
    cursor = 0
    for span in spans:
        if span.start < cursor:
            continue
        pieces.append(text[cursor:span.start])
        token = (span.category, span.key)
        if token not in assigned:
            number = next_number[span.category]
            next_number[span.category] = number + 1
            label = PLACEHOLDERS[span.category]
            assigned[token] = f"[{label}_{number}]"
        pieces.append(assigned[token])
        counts[span.category] += 1
        cursor = span.end
    pieces.append(text[cursor:])
    return "".join(pieces), counts


def format_summary(counts: dict[str, int]) -> str:
    parts = []
    for key, singular, plural in SUMMARY_LABELS:
        count = counts[key]
        label = singular if count == 1 else plural
        parts.append(f"{count} {label}")
    line = "Redacted " + ", ".join(parts) + "."
    return f"{line}\n{REMINDER}\n"


def read_input(path: str | None) -> str:
    if path is None or path == "-":
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def write_output(text: str, path: str | None) -> None:
    if path is None:
        sys.stdout.write(text)
        return
    Path(path).write_text(text, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Redact sensitive details from contractor field notes on this computer. "
            "Nothing is sent over the network."
        )
    )
    parser.add_argument(
        "input_path",
        nargs="?",
        help="Text file to read. Reads stdin if omitted. Use - for stdin.",
    )
    parser.add_argument(
        "--output",
        metavar="PATH",
        help="Write redacted text to this file instead of the screen.",
    )
    parser.add_argument(
        "--term",
        action="append",
        default=None,
        metavar="NAME",
        help="Name or phrase to redact, such as a client or a job. Repeat for each one.",
    )
    parser.add_argument(
        "--terms-file",
        metavar="PATH",
        help="Text file with one name or phrase per line. Blank lines and # comments are ignored.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print the redaction counts only. Do not write redacted text.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        terms = load_terms(args.term, args.terms_file)
    except (OSError, UnicodeError) as exc:
        print(f"Could not read terms file: {exc}", file=sys.stderr)
        return 1
    try:
        text = read_input(args.input_path)
    except (OSError, UnicodeError) as exc:
        print(f"Could not read input: {exc}", file=sys.stderr)
        return 1

    redacted, counts = redact(text, terms)
    if not args.dry_run:
        try:
            write_output(redacted, args.output)
            sys.stdout.flush()
        except (OSError, UnicodeError) as exc:
            print(f"Could not write output: {exc}", file=sys.stderr)
            return 1
    sys.stderr.write(format_summary(counts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
