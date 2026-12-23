# SPDX-License-Identifier: MIT
"""Fastest run-length decoder.

Reads the single input file in MAKEFUN_INPUT_DIR (default /input), holding
one line of <letter><count> pairs, and writes the decoded letters plus one
LF to the matching .out file in MAKEFUN_OUTPUT_DIR (default /output).

Method (benchmarked against regex, byte/char loops, int conversion and
piece-table variants): two bytes.translate+split passes in C split the line
into its letters and its count tokens; a dict built only from the distinct
count tokens (a few hundred at most) turns tokens into ints far faster
than int() per pair or a prebuilt cache; map(mul, letters, counts) joined
with b''.join expands every run in C.
"""
import os
from operator import mul

# Translate tables: letters (and the trailing LF) become spaces, leaving the
# count tokens; digits (and the LF) become spaces, leaving the letters.
_t = bytearray(range(256))
_t[97:123] = b" " * 26
_t[10] = 32
_TO_COUNTS = bytes(_t)
_t = bytearray(range(256))
_t[48:58] = b" " * 10
_t[10] = 32
_TO_LETTERS = bytes(_t)
del _t

_in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
_out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
_name = os.listdir(_in_dir)[0]

_fd = os.open(_in_dir + "/" + _name, os.O_RDONLY)
# One read: at most 100,000 pairs decoding to at most 1,000,000 letters
# keeps the line well under 2 MiB.
_data = os.read(_fd, 1 << 21)
os.close(_fd)

_tokens = _data.translate(_TO_COUNTS).split()
_cache = {tok: int(tok) for tok in set(_tokens)}
_out = b"".join(
    map(mul, _data.translate(_TO_LETTERS).split(), map(_cache.__getitem__, _tokens))
) + b"\n"

_out_name = _name[:-3] + ".out" if _name.endswith(".in") else _name + ".out"
_fd = os.open(_out_dir + "/" + _out_name, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
_written = os.write(_fd, _out)
while _written < len(_out):
    _written += os.write(_fd, memoryview(_out)[_written:])
os.close(_fd)
