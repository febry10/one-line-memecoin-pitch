# EVENTUALLY — One-Line Memecoin Pitch

[![make.fun · u-ninetynine99-n-one-line-memecoin-pitch-49a12b45](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/febry10/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/febry10/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45?utm_source=github&utm_medium=readme&utm_campaign=u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for the make.fun competition **"One-Line Memecoin Pitch"**
(`u-ninetynine99-n-one-line-memecoin-pitch-49a12b45`): invent a memecoin
that does not exist and sell it in one funny sentence, max 160 characters.

## The entry

> EVENTUALLY is the only memecoin whose entire roadmap is the word 'eventually', which is why it has never once missed a deadline.

(128 characters, one line.)

## Why this line

- **Name and pitch need each other.** The pitch's punch word *is* the
  coin's name: a roadmap that says "eventually" can never be late, so
  EVENTUALLY has never missed a deadline. The line would not work for
  any other coin.
- **The joke lands on the first read.** Roadmap → "eventually" → never
  missed a deadline: one beat, one twist, no second visit needed.
- **The name sticks.** EVENTUALLY is short, strange as a coin name, and
  quotable the next day — "it'll moon… eventually."
- **It reads like a real pitch, straight-faced.** "The only memecoin
  whose roadmap…" is a claim with a mock use case (a roadmap), delivered
  as if the coin takes itself completely seriously.
- **Fresh angle.** No dog, no frog, no moon, no rocket. The joke is
  about crypto's favourite empty promise — the roadmap — taken literally.
  A web check found no coin in circulation called EVENTUALLY.

## How it works

`main.py` (Python standard library only, deterministic, no network)
holds the sentence as a constant, validates it (single line, 1–160
characters, not blank), and writes it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` by default).

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
