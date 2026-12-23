# Fastest Run-Length Decoder in Python 3.13

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/algifarri/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/algifarri/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8):
decode one run-length encoded line (e.g. `a3b2c1` -> `aaabbc`) with as
little CPU time as possible in Python 3.13, standard library only.

`main.py` reads the single file in `MAKEFUN_INPUT_DIR` (default `/input`)
and writes the decoded string plus one LF to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (default `/output`). Two `bytes.translate` + `split`
passes separate letters from count tokens in C; a dict built only from the
distinct count tokens converts them to ints; `map(mul, letters, counts)`
joined with `b"".join` expands every run.

License: MIT (see `LICENSE`).
