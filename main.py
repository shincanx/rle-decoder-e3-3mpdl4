"""Fastest run-length decoder: one struct pack expands every run.

The input line is pairs like a3b2c1 (letter, decimal count), at most
100,000 pairs decoding to at most 1,000,000 letters.

Idea: shift the line one byte left and translate every letter (and the
trailing newline) to 's'.  a3b2c1\n becomes the struct format 3s2s1s.
Each argument is a block of one letter repeated 9,999 times; struct
pack truncates each block to its count, so a single C pack call writes
the whole decoded string.  Counts above the block size would be
NUL-padded by pack, which is detected with one memmem scan and retried
with 99,999-blocks, then a slow exact path.  Short lines skip the
struct import entirely.
"""
import os

idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(idir)[0]
fd = os.open(idir + "/" + name, os.O_RDONLY)
data = os.read(fd, 1 << 21)
os.close(fd)

if len(data) < 3072:
    # Small line: plain loop, no struct import cost.
    res = []
    i = 0
    n = len(data)
    while i < n and data[i] != 10:
        j = i + 1
        c = 0
        while j < n and 48 <= data[j] <= 57:
            c = c * 10 + data[j] - 48
            j += 1
        res.append(data[i:i + 1] * c)
        i = j
    out = b"".join(res)
else:
    from struct import Struct

    # Format: data shifted left one byte, letters and LF -> 's'.
    fmt = data[1:].translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b"s" * 27))
    letters = data.translate(None, b"0123456789\n")
    blocks = [b""] * 97 + [bytes([i]) * 9999 for i in range(97, 123)]
    pack = Struct(fmt).pack
    out = pack(*map(blocks.__getitem__, letters))
    if b"\x00" in out:
        # Some count exceeded 9,999: retry with bigger blocks, and
        # only if that still NUL-pads fall through to the exact scan.
        blocks = [b""] * 97 + [bytes([i]) * 99999 for i in range(97, 123)]
        out = pack(*map(blocks.__getitem__, letters))
    if b"\x00" in out:
        # A count exceeded the block size and pack NUL-padded it.
        # Re-decode exactly with a plain scan (rare: huge single runs).
        res = []
        i = 0
        n = len(data)
        while i < n and data[i] != 10:
            j = i + 1
            c = 0
            while j < n and 48 <= data[j] <= 57:
                c = c * 10 + data[j] - 48
                j += 1
            res.append(data[i:i + 1] * c)
            i = j
        out = b"".join(res)

ofd = os.open(odir + "/" + name[:-3] + ".out",
              os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.writev(ofd, [out, b"\n"])
os._exit(0)
