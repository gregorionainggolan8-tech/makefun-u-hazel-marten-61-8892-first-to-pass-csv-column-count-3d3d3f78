# CSV column count

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gregorionainggolan8-tech/makefun-u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gregorionainggolan8-tech/makefun-u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

For each line of the input file, writes how many CSV fields it has by the
brief's scanner: a double-quote toggles the in-quotes flag wherever it
stands, except that a double-quote immediately followed by another
double-quote while inside quotes consumes both as a literal and leaves
the flag on; a comma while the flag is off ends a field.

## How it works

After any prefix of a line, the flag equals the parity of the number of
double-quotes in that prefix: a consumed pair adds two quotes and leaves
the flag unchanged, a toggling quote adds one and flips it. So a comma
is a field boundary exactly when an even number of double-quotes precede
it. Splitting a line at its double-quotes gives pieces that alternate
outside/inside quotes starting outside, and the field count is one plus
the commas in the even pieces. Lines with no comma, or no double-quote,
take a direct counting path.

The program works on raw bytes. Only comma (0x2C), double-quote (0x22)
and LF (0x0A) matter, and none of them can occur inside a multi-byte
UTF-8 sequence, so a BOM, NUL bytes, emoji and other scripts' commas or
quotation marks are handled exactly. Lines end at LF only; empty lines
count as one field each.

## Run

`main.py` (Python 3.13, standard library only) reads the only file in
`/input` (`<id>.in`) and writes `/output/<id>.out`, one field count per
line. `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override the
directories for local grading.
