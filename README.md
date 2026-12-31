# First to pass: CSV column count

Counts the fields of every line of a CSV-like file with the competition's scanner: a double-quote
toggles the quoted flag (a doubled quote inside quotes is one literal quote and leaves the flag on),
and a comma while the flag is off ends a field.

The flag is the parity of the quotes seen so far, so splitting a line on `"` leaves the outside
segments at even indices: the field count is one plus the commas in those segments.

Run: `python3 main.py`, with the input in `$MAKEFUN_INPUT_DIR` (or `/input`) and the answer written
to `$MAKEFUN_OUTPUT_DIR` (or `/output`).

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78

Referral code: `3xb1j4nz` - https://make.fun/r/3xb1j4nz

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/malikali2026/csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/malikali2026/csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
