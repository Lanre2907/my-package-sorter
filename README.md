# Package Sorter (Core Engineering Technical Screen)

Implements `'sort(width, height, length, mass)' to route packages into:

- 'STANDARD' – not bulky and not heavy
- 'SPECIAL' – bulky or heavy
- 'REJECTED' – bulky and heavy

## Rules (from prompt)

A package is **bulky** if:
- volume (W × H × L) ≥ 1,000,000 cm³, or
- any dimension ≥ 150 cm

A package is **heavy** if:
- mass ≥ 20 kg

Note: thresholds are treated as inclusive (≥).

## Run

```bash
python3 demo.py