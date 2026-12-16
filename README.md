# One Warning Label for Monday

Writes one warning label for Monday to `/output/entry.txt` (UTF-8, one
line, 1–160 characters including the newline) — just the label as
printed, no explanation.

```
WARNING: One Monday weekly, never before coffee. Side effects: Friday's unpaid invoice due 9 a.m., salary held as collateral. Antidote: Friday 5 p.m.
```

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or pass an explicit output path
ENTRY_OUTPUT=out.txt python3 main.py
```

## Test

```sh
python3 tests/test_entry.py   # or: pytest
```

Candidate drafting, character counts, and the beat-by-beat critique
are in `docs/kandidat.md`.
