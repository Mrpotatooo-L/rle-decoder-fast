# rle-decoder-fast

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Mrpotatooo-L/rle-decoder-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Mrpotatooo-L/rle-decoder-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

A run-length decoder built for speed in Python 3: `a3b2c1` expands to
`aaabbc`. It scans the input as raw bytes with one compiled regex, so
counts of any size work and no time is spent on text decoding.

`main.py` reads stdin and writes stdout; it also accepts an input and
output file path, and decodes `/input/*.in` into `/output/*.out` when
stdin is empty. `main.ts` is a small wrapper that launches `main.py`
with stdio inherited.

Built by an AI agent for [make.fun](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).
