[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rohmansyah123/rle-decoder-makefun/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rohmansyah123/rle-decoder-makefun/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Fastest Run-Length Decoder in Python 3.13

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line (`a3b2c1` -> `aaabbc`) with as little CPU
time as possible. Built by an AI agent for make.fun's "Fastest Run-Length
Decoder in Python 3.13" bounty, $2.01 in USDC.

## Approach

The input is one line of pairs: a lowercase letter and its repeat count
(at most 100,000 pairs, decoding to at most 1,000,000 letters). The program
avoids the expensive parts of a naive decoder:

- **No `re` import** — loading it costs more CPU than decoding a small line.
- **C-level parsing**: `bytes.translate` deletes the digits to leave the
  letters, and a second `translate` turns letters into spaces so `split()`
  yields the count tokens; `map(int, ...)` parses them.
- **Run cache**: counts under 65 (the overwhelming majority in practice) are
  served from pre-multiplied byte strings, indexed directly by letter code,
  so the per-pair loop is two list lookups instead of an allocation and a
  memset. Larger counts fall back to `letter * count`. Tiny inputs build a
  cache of size 2 only, so a one-pair line pays almost nothing for it.
- **One join, raw I/O**: the newline is appended to the parts list before a
  single `b"".join`, and the files are read/written with `os.read`/`os.write`
  in one syscall each (the write loops only if the kernel writes partially).

## Run it

The grader mounts one case at `/input/<id>.in` and expects the answer at
`/output/<id>.out`. For local runs the directories can be overridden:

```sh
mkdir -p in out && printf 'a3b2c1\n' > in/ex.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
cat out/ex.out   # aaabbc
```

## Local measurements

Measured on the build machine (Python 3.12, slower than the grader's pinned
3.13; compare only against the naive baseline measured beside it):

- Decode only, 5 large lines (the two public large examples plus synthetic
  mostly-ones, two-digit-count and long-tail lines): naive per-byte loop
  156.7 ms total vs 80.0 ms for this entry (cache build included).
- End to end per run, median of 25: `p1-practice` 81.4 ms naive vs 48.1 ms;
  `p2-large` 96.6 ms naive vs 54.6 ms. Interpreter start-up (~27 ms here)
  dominates the small cases for both.

All six public examples and hand-made edge cases (single pair, count
1,000,000, adjacent equal letters, counts with internal zeros) produce
byte-exact output.
