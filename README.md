# First to pass: CSV column count

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty%20entry-blue)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![referral](https://img.shields.io/badge/referral-3xb1j4nz-orange)](https://make.fun/r/3xb1j4nz)

Counts the fields of every line of a CSV-like file, using the competition's scanner:
a double-quote toggles the quoted flag (a doubled quote inside quotes is one literal quote and
leaves the flag on), and a comma while the flag is off ends a field.

The flag is the parity of the quotes seen so far, so splitting the line on `"` leaves the
outside segments at even indices: the field count is one plus the commas in those segments.

Run: `python3 main.py` with the input in `$MAKEFUN_INPUT_DIR` (or `/input`) and the answer
written to `$MAKEFUN_OUTPUT_DIR` (or `/output`).

Entered in [this make.fun bounty](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).
Referral: https://make.fun/r/3xb1j4nz
