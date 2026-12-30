"""CSV column count by the brief's scanner.

Scanner: a double-quote toggles the in-quotes flag, except that a
double-quote immediately followed by another double-quote while inside
quotes consumes both as a literal and leaves the flag on. A comma while
the flag is off is a field boundary; the field count is boundaries + 1.

Key observation: after any prefix of a line, the flag equals the parity
of the number of double-quotes in that prefix. A consumed pair adds two
quotes and leaves the flag unchanged; a single toggling quote adds one
quote and flips the flag. So a comma is a boundary exactly when an even
number of double-quotes precede it in its line. Splitting a line at its
double-quotes therefore gives pieces that alternate outside/inside,
starting outside, and the boundaries are the commas in the even pieces.

Only the bytes 0x2C (comma), 0x22 (double-quote) and 0x0A (LF) matter.
None of them can occur inside a multi-byte UTF-8 sequence, so working
on raw bytes is exact for valid UTF-8 input holding a BOM, NUL bytes,
emoji, or any other script. Lines end at LF only; no other character
splits a line.
"""

import os


def field_count(line):
    # Fast paths for the common short lines: no comma means one field
    # whatever the quotes do, and with no double-quote every comma is
    # a boundary. Both checks and the count run at C speed.
    if b"," not in line:
        return 1
    if b'"' not in line:
        return line.count(b",") + 1
    # Pieces alternate outside/inside quotes, starting outside.
    pieces = line.split(b'"')
    boundaries = 0
    for piece in pieces[::2]:
        boundaries += piece.count(b",")
    return boundaries + 1


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = sorted(os.listdir(input_dir))
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]

    with open(os.path.join(input_dir, in_name), "rb") as handle:
        data = handle.read()

    # Every line ends with LF, the last one too, so splitting on LF
    # leaves one trailing empty piece that is not a line. Empty lines
    # anywhere else (including a final empty line, i.e. two trailing
    # LFs) survive as empty pieces and count as one field each.
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()

    out_lines = [str(field_count(line)) for line in lines]

    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        if out_lines:
            handle.write(("\n".join(out_lines) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
