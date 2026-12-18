# Field notes redactor

This tool runs 100% locally on your own computer. It never sends files to any server. It reads a text file, or text you pipe in, and writes a redacted copy to your screen or to a file you name. No account, no upload, and no network call.

Use it on field notes, scope summaries, and bid text before you paste any of that into an AI tool. It is a filter, not a judgment. A person still has to read the output.

You need Python 3. There is nothing to install.

The practice file in this folder is fictional. It is not a real client, site, price, or company.

## What it replaces

Each distinct value gets the next number in its group. The same value keeps that number when it shows up again. A phone written two ways is one phone. A price with or without a comma is one price. `Rd` and `Road` share one address placeholder.

| It finds | Placeholder |
| --- | --- |
| Dollar amounts and unit prices, such as `$42,500`, `$125.00/hr`, and `$18/cy` | `[AMOUNT_1]` |
| US phone numbers | `[PHONE_1]` |
| Email addresses | `[EMAIL_1]` |
| Social Security numbers and EINs written with a dash | `[ID_1]` |
| Street addresses with a house number and a common suffix, such as `1840 Practice Lot Drive` or `15 N. Main St`, and a house number plus `Highway` or `Hwy` and a route number | `[ADDRESS_1]` |
| Names and job phrases you pass in | `[TERM_1]` |

Names are not automatic. A client, a person, a subdivision, or a job name is removed only if you pass it with `--term` or `--terms-file`. Matching ignores case. When two of your terms overlap, the longer phrase wins.

The counts print in the terminal. They count replacements, so a repeated phone adds to the phone count and still keeps one placeholder. The counts are not written into the note. With `--output`, the note goes to the file and the counts stay on the screen.

## Quick start

From this folder:

```bash
python3 redact.py sample_field_notes.txt \
  --term "Sample Creek Storage" \
  --term "Jordan Hale" \
  --term "Alex Morgan" \
  --term "Practice Lot Grading"
```

You should see placeholders where the sample had prices, phones, emails, the street address, the fictional EIN, and those four names. Quantities such as `220 feet` and `15-inch` stay. The last line on the terminal tells you to read the output yourself.

## Examples

Repeat `--term` once per name.

```bash
python3 redact.py sample_field_notes.txt \
  --term "Sample Creek Storage" \
  --term "Jordan Hale"
```

Or keep the names in a text file, one per line. Blank lines and lines that start with `#` are ignored.

```text
# job-terms.txt
Sample Creek Storage
Jordan Hale
Alex Morgan
Practice Lot Grading
```

```bash
python3 redact.py sample_field_notes.txt \
  --terms-file job-terms.txt \
  --output redacted.txt
```

`--output` writes the redacted note to that file. An existing file at that path is replaced.

See the counts without printing the note:

```bash
python3 redact.py sample_field_notes.txt \
  --terms-file job-terms.txt \
  --dry-run
```

`--dry-run` does not print the note and does not write `--output`.

To pipe notes in:

```bash
python3 redact.py --term "Jordan Hale" < sample_field_notes.txt
```

## What a person still has to check by hand

Read the whole output before it goes into any AI tool. The script misses things a person would catch.

- **Abbreviations and short forms.** `CR 72`, `MP 12`, `Sta 4+50`, and a road the crew only calls "the pike" may still be in the text. A price written as `USD 500`, or written out in words, stays. An SSN or EIN typed as nine digits with no dash is not removed.
- **Parcel numbers, lot numbers, and map numbers.** Those are not street addresses. Take them out if the job is not public.
- **Local landmarks.** "The pad by the church," "across from the old mill," and "the gate at the quarry" can identify a site with no street number. A route with no house number, such as "off Highway 72," stays in the note.
- **Names you did not list.** A client, a superintendent, a subdivision, or a crew member stays in the note until you pass that name as a term.
- **Gate codes, account numbers, and bid numbers.** This tool does not know those patterns.
- **NDA-restricted scope.** If the notes, the drawing, or the email are marked confidential or covered by a nondisclosure agreement, do not paste them. Redacting a few numbers does not lift that restriction. Another contractor's prices stay out.
- **Government, laboratory, and nuclear work.** On Y-12, Oak Ridge National Laboratory, Tennessee Valley Authority sites, and jobs run for them, the owner's rules win. Many of those sites restrict anything that uploads site information. If you are not sure a note can be shared, leave it out. This tool does not make a restricted job safe to paste.

Check every quantity, price, date, and safety statement again after you use any AI draft. The redactor does not price the job, and it does not decide the note is safe.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s tools/field-notes-redactor -v
```
