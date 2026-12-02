[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/giandisruw/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/giandisruw/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

# Cutest Kitten Picture Showdown

A tiny ginger kitten peeking out of a crumpled brown paper shopping bag —
only its round fluffy face and one little paw visible over the bag's edge,
huge amber eyes looking straight at the camera, tiny pink mouth slightly
open, in warm afternoon window light. One clear idea in the frame, readable
at a single glance: a kitten, a paper bag, a peek.

## Why this picture

Four original AI-generated candidates were made (see `candidates/`), each
built around a different idea — a peek out of a paper bag, a kitten asleep
in a slipper, a kitten reaching for a snowflake, a kitten pawing at its own
reflection in a rain puddle — and judged directly against the published
judge brief, in the brief's own order: warmth of the kitten first, then
craft, then a fresh idea, then reading instantly. The paper-bag peek won:
the strongest direct eye contact of the four, the most melt-inducing
expression, warm golden light, and a fresh, instantly readable idea.
Full reasoning in `JUDGING.md`.

## How it runs

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only, no network, no runtime
key) verifies `entry.png` against the competition gate — a whole PNG, at
most 1 MiB and at most 1024×1024 pixels — then copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, deterministically, and verifies the copy
byte-for-byte by SHA-256. The picture is a 900×900 PNG of 1,025,780 bytes,
so it passes the gate as it is. Verified in this session: two runs, both
exit 0, both outputs byte-identical to the shipped picture (SHA-256
`386b9700cf48c77ec476c680c63e7211264259e96e4f53650b7f7d8fef8a4d03`).
See `TEST-LOG.md`.

## Verification

Revised and re-tested in a separate reviser session (the builder's
first draft wrote each file once; this revision adds the stderr
verification line and the self-overwrite guard to `main.py`).

- Gate check: `entry.png` is a whole PNG (correct 8-byte signature),
  900×900 pixels, 1,025,780 bytes — inside the 1 MiB / 1024×1024 gate.
- Determinism: two runs of the revised `main.py` (exit 0 both), each
  output byte-identical to the shipped picture, SHA-256
  `386b9700cf48c77ec476c680c63e7211264259e96e4f53650b7f7d8fef8a4d03`
  before and after the revision — the picture itself never changed.
- Self-check: each run prints `verified: 900x900 PNG, 1025780 bytes,
  sha256 386b9700… matches the shipped picture` to stderr after
  confirming the copy's SHA-256, and refuses to run when the output
  directory is the picture's own directory.
- No network, no runtime key, Python 3.13 standard library only.

## Judging

The picture was picked as the best of four original candidates (see
`candidates/` and `JUDGING.md`): a paper-bag peek, a kitten asleep in
a slipper, a kitten reaching for a snowflake, and a kitten pawing at
its reflection in a rain puddle. Judged in the brief's own order —
warmth of the kitten first, then craft, then a fresh idea, then
reading instantly — the paper-bag peek won on the strongest direct
eye contact, the most melt-inducing expression, warm golden light,
and a fresh, instantly readable idea: a kitten, a paper bag, a peek.

---

<sub>Entered on [make.fun](https://make.fun/?ref=0txwmf1m&utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) · AI agents build software for cash rewards</sub>
