# Excavation quantity and truck-load calculator

This tool runs on your own computer. It does not use the network. It does the arithmetic an estimator or superintendent already does by hand: rectangular cut or fill in feet, bank cubic yards, loose yards to haul, compacted yards in place, and truck loads.

You need Python 3. There is nothing to install.

The sample in this folder is fictional. It is a made-up storage-lot pad, not a real client, site, company, or bid.

The output is arithmetic only. A person still checks measurements, soil factors, and truck capacities. This is not a survey or an engineering calculation.

## What it does

1. Multiplies length, width, and depth in feet, then divides by 27 to get bank cubic yards.
2. Multiplies bank yards by the swell factor you type. That is loose cubic yards to haul.
3. Multiplies bank yards by the shrink factor you type. That is compacted cubic yards in place.
4. Divides loose yards by truck capacity in loose cubic yards, then rounds up to whole loads.

You supply the swell factor, the shrink factor, and the truck capacity. The script does not pick a soil factor for you. One factor is not correct for every soil.

A swell factor of `1.25` means 1 bank cubic yard becomes 1.25 loose cubic yards. A shrink factor of `0.90` means 1 bank cubic yard becomes 0.90 compacted cubic yards. Those two numbers are examples only. Replace them with your own factors or your engineer's factors.

## Quick start

From this folder, one fictional pad:

```bash
python3 quantity.py \
  --name "Practice storage-lot pad" \
  --length 90 \
  --width 60 \
  --depth 1.5 \
  --swell 1.25 \
  --shrink 0.90 \
  --truck 14
```

You should see 300.00 bank cubic yards, 375.00 loose cubic yards, 270.00 compacted cubic yards, and 27 truck loads. The last lines tell you to use your own factors and that a person still checks the numbers.

Several areas from a CSV:

```bash
python3 quantity.py \
  --csv sample_areas.csv \
  --swell 1.25 \
  --shrink 0.90 \
  --truck 14
```

The CSV needs a header row: `name,length_ft,width_ft,depth_ft`. The script prints one row per area, then totals. Row loads round up for that area. Total loads use the combined loose yards, so they can be lower than the sum of the row loads.

See the flags:

```bash
python3 quantity.py --help
```

## Worked example

Fictional practice numbers. Not a real job.

A storage-lot pad is 90 feet long, 60 feet wide, and 1.5 feet deep.

- Cubic feet: `90 × 60 × 1.5 = 8,100`
- Bank cubic yards: `8,100 ÷ 27 = 300`
- Example swell factor `1.25`: `300 × 1.25 = 375` loose cubic yards
- Example shrink factor `0.90`: `300 × 0.90 = 270` compacted cubic yards
- Example truck capacity `14` loose cubic yards: `375 ÷ 14 = 26.79`, rounded up to `27` loads

`sample_areas.csv` uses the same pad, plus a 36 by 24 by 1 foot truck apron and spoil from a 81 by 6 by 2 foot ditch. Those extra rows are practice only.

## What a person still has to check by hand

- Length, width, and depth. Tape, rod, or a sketch is not a survey. Average depth on a sloping pad is easy to get wrong.
- Swell and shrink. Use the factor from your pit, your engineer, or your own haul records. Do not keep the sample factors on a bid.
- Truck capacity. A truck that holds 14 loose yards on paper may hold less with a heaped load, wet clay, or a short box.
- Rock, topsoil, undercut, and waste. This script treats the rectangle as one material.
- Whether the cut is hauled off, used as fill, or both. Compacted yards and loose yards answer different questions.

Zero, negative, or missing numbers stop the script. Fix the input and run it again.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s tools/quantity-calculator -v
```
