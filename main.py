# Fastest run-length decoder: C-level translate/split/int parsing, a cache of
# pre-multiplied runs for counts under 65, one join, raw os file I/O, no re.
import os

i = os.getenv("MAKEFUN_INPUT_DIR", "/input")
o = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
n = os.listdir(i)[0]
d = os.read(os.open(i + "/" + n, os.O_RDONLY), 1048576)
s = [b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l", b"m",
     b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z"]
k = 65 if len(d) > 999 else 2
r = [None] * 97 + [[y * c for c in range(k)] for y in s]
p = [r[l][c] if c < k else r[l][1] * c for l, c in zip(
    d.translate(None, b"0123456789\n"),
    map(int, d.translate(bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)).split()))]
p.append(b"\n")
t = b"".join(p)
f = os.open(o + "/" + n[:-2] + "out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
w = os.write(f, t)
while w < len(t):
    w += os.write(f, t[w:])
