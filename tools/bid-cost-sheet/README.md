# Contractor bid and markup sheet

This tool runs locally on your own computer with Python 3. It does not use the network. It reads a CSV of job line items and prints an itemized bid summary: line costs, category subtotals, overhead, markup, contingency, and tax on the rows you mark taxable.

There is nothing to install.

The sample in this folder is fictional. It is a made-up gravel pad and driveway culvert, not a real client, site, company, or bid.

The output is arithmetic only. A person still checks quantities, unit costs, exclusions, and local tax rules. This is not a bid form and it is not a tax ruling.

## What it does

1. Reads each line item and multiplies quantity by unit cost. That product is the line cost, rounded to the nearest cent.
2. Adds the line costs in each category and shows that category as a percent of direct cost.
3. Adds overhead as a percent of direct cost.
4. Adds markup. Flat markup is a percent of direct cost plus overhead. Split markup uses one percent for `materials` and another percent for every other category.
5. Adds contingency as a percent of direct cost plus overhead plus markup.
6. Adds tax only on rows marked `taxable=yes`. Tax is that tax rate times those rows' direct line costs. It is not tax on the marked-up bid total.

You supply the overhead, markup, contingency, and tax rate. The script does not pick a shop rate or a local sales-tax rate for you. A blank `taxable` cell counts as `no`. The script does not assume materials are taxable.

## Quick start

From this folder, the fictional sample with no add-ons:

```bash
python3 bid_sheet.py sample_bid.csv
```

You should see twelve line items, category subtotals for labor, equipment, materials, hauling, and subcontractor, a direct cost of `$19,339.00`, and a total bid of `$19,339.00`. Overhead, markup, contingency, and tax stay at zero until you type them.

The same sample with practice percents:

```bash
python3 bid_sheet.py sample_bid.csv \
  --title "Sample Gravel Pad and Driveway Culvert — Fictional Example" \
  --overhead 10 \
  --markup 12 \
  --contingency 5 \
  --tax-rate 7
```

Those percents are examples only. Replace them with your own rates. With those practice numbers the printout shows overhead `$1,933.90`, markup `$2,552.75`, contingency `$1,191.28`, tax `$445.27` on the taxable material rows, and a total bid of `$25,462.20`.

Split markup, for a shop that marks materials separately from labor, equipment, hauling, and subcontract:

```bash
python3 bid_sheet.py sample_bid.csv \
  --title "Sample Gravel Pad and Driveway Culvert — Fictional Example" \
  --overhead 10 \
  --material-markup 8 \
  --non-material-markup 15 \
  --contingency 5 \
  --tax-rate 7
```

Markdown, if you want to paste the summary into a note you will edit:

```bash
python3 bid_sheet.py sample_bid.csv --format markdown
```

See the flags:

```bash
python3 bid_sheet.py --help
```

## CSV columns

The CSV needs a header row. Required columns: `item`, `category`, `quantity`, `unit`, `unit_cost`. Optional column: `taxable`.

| Column | What to put in it |
| --- | --- |
| `item` | Short name of the line, such as `Crusher-run` or `Dozer`. |
| `category` | Cost group. The sample uses `labor`, `equipment`, `materials`, `hauling`, and `subcontractor`. Other names are allowed. Split markup treats only `materials` as material. Matching ignores case. |
| `quantity` | How many units. Zero is allowed. A negative number is not. |
| `unit` | `hr`, `ton`, `lf`, `cy`, `ls`, or the unit you already use. |
| `unit_cost` | Your cost for one unit, before overhead and markup. |
| `taxable` | `yes`, `no`, `true`, `false`, `1`, or `0`. Blank or a missing column counts as `no`. |

`sample_bid.csv` is the fictional gravel pad and driveway culvert. The quantities and unit costs are practice numbers so you can see the shape of a sheet. Do not treat them as production rates or as a price for a real job.

## Flat markup and split markup

Flat markup is one `--markup` percent on all direct cost plus overhead. Use that when the shop puts the same markup on every category.

Split markup is `--material-markup` and `--non-material-markup`. Use that when materials carry a different markup from labor, equipment, hauling, and subcontract. Overhead is shared in proportion to each group's share of direct cost, then each markup percent applies to that group's direct cost plus its share of overhead. If you pass only one of the two split flags, the other counts as zero.

Do not combine `--markup` with either split flag. The script stops and tells you to pick one method.

## Worked example

Fictional practice numbers. Not a real job.

Direct cost on the sample is `$19,339.00`. Materials are `$6,361.00` and are marked taxable. The other categories add to `$12,978.00`.

With `--overhead 10 --markup 12 --contingency 5 --tax-rate 7`:

- Overhead: `19,339.00 × 0.10 = 1,933.90`
- Markup base: `19,339.00 + 1,933.90 = 21,272.90`
- Markup: `21,272.90 × 0.12 = 2,552.75`
- Contingency base: `21,272.90 + 2,552.75 = 23,825.65`
- Contingency: `23,825.65 × 0.05 = 1,191.28`
- Tax on taxable items: `6,361.00 × 0.07 = 445.27`
- Total bid: `23,825.65 + 1,191.28 + 445.27 = 25,462.20`

Each of those add-on lines is rounded to the nearest cent. The total is the sum of the rounded lines.

## What a person still has to check by hand

- Takeoff quantities. A CSV row is only as good as the measurement, the truck ticket, or the sketch behind it.
- Rock, unsuitable soil, undercut, and other exclusions. This script prices the rows you typed. It does not add a rock clause or an unsuitable-soil allowance unless you put that row in the file.
- Mobilization, permits, bonding, and fuel surcharges. Add them as line items if they belong on this bid. The sample leaves them out on purpose.
- Prevailing wage, overtime, and crew mix. A labor rate in the CSV is the number you typed, not a wage determination.
- Local sales tax rules. Mark a row `taxable=yes` only if your bookkeeper or the local rule says that row is taxable. The script does not decide Tennessee or county tax.
- Unit costs. Use the quote, the rental ticket, or the shop rate you trust. Do not keep the sample costs on a live bid.
- Final owner or estimator sign-off. The printout is a worksheet. A person still signs the bid.

Missing columns, negative numbers, bad `taxable` values, and non-numeric quantities or costs stop the script. Fix the input and run it again.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s tools/bid-cost-sheet -v
```
