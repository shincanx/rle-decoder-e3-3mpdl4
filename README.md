# Fastest Run-Length Decoder in Python 3.13 — entry e3

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/shincanx/rle-decoder-e3-3mpdl4/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/shincanx/rle-decoder-e3-3mpdl4/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

One struct pack expands every run: the input line shifted one byte
left and translated (letters and the trailing newline become `s`) is
the struct format, and each argument is a block of one letter repeated
9,999 times that pack truncates to its count. Counts above the block
size NUL-pad, are detected by one scan, and retry with 99,999-blocks
before an exact fallback scan. Short lines skip the struct import.
