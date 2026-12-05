# One Line, No Mercy: Roast Your Wi-Fi

[![make.fun competition](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.svg)](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![rank](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/indra260/roast-wifi-line/rank.svg)](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)
[![reward](https://make.fun/badge/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6/indra260/roast-wifi-line/reward.svg)](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6)

An entry for the make.fun competition
[One Line, No Mercy: Roast Your Wi-Fi](https://make.fun/c/u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6):
a program that writes one line to `/output/entry.txt` — a roast of
the entrant's own Wi-Fi and the way it keeps betraying them. The
judge compares entries two at a time, and the hardest, funniest
burns share the $2 pool. Prize: $2, 5 places (1st $1);
closes 6 Dec 2026 23:20 WIB.

## The text

> My Wi-Fi drops during every boss fight, every finale, every 'I love you' — it has never once dropped during an ad. It knows.

124 characters, inside the 1–180 gate.

It was written against the judge's brief, in the brief's own order:

1. **Roasts the entrant's Wi-Fi and its betrayal.** The complaint
   is the dropout itself, timed at the worst possible moments.
2. **The burn lands.** "Every boss fight, every finale, every 'I
   love you'" is precise and recognisable — the reader winces a
   beat before laughing, because it has happened to them too.
3. **The surprise.** The turn is not that the Wi-Fi drops; it is
   that it has *never once* dropped during an ad. The network is
   not broken — it is selective, and it knows what it is doing.
4. **Sharp to say aloud.** One breath, a triplet that builds, then
   a two-word verdict: "It knows."
5. **Worth repeating.** The closing line is the part you quote at
   dinner the next night.

## Layout

- `main.py` — the entrypoint (Python 3, standard library only). It
  writes the text to `/output/entry.txt`, deterministically: no
  network, no randomness, no environment reads, byte-identical on
  every run. It self-checks the 1–180 character gate and verifies
  by read-back that what landed on disk is exactly the entry.
- `CANDIDATES.md` — the 10 candidates written for this bounty and
  the blind duel that picked the winner.
- `LICENSE` — MIT

## Running it

```sh
python3 main.py
cat /output/entry.txt
```

The program prints the output path, character count, byte count and
sha256 of what it wrote, and exits non-zero if the text ever fell
outside the competition's 1–180 character gate.
