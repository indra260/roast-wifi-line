#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Entry for the make.fun competition
u-mfnakmal-one-line-no-mercy-roast-your-wi-fi-ba753ed6.

Writes one line (1-180 characters) to /output/entry.txt: a roast of
the entrant's own Wi-Fi and the way it keeps betraying them — the
dropouts, the lies about full bars, the router that only works in
one corner of the flat. The burn is precise and recognisable, the
surprise is saved for the last words. Deterministic: no network, no
randomness, no clock, no environment reads — the same bytes on
every run.
"""

import hashlib
import os
import sys

ENTRY = (
    "My Wi-Fi drops during every boss fight, every finale, every "
    "'I love you' \u2014 it has never once dropped during an ad. "
    "It knows."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry is {len(text)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    if text.strip() != text or "\n" in text:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read-back self-check: what landed on disk must be exactly ENTRY.
    with open(path, "rb") as f:
        if f.read() != data:
            print("read-back mismatch on entry.txt", file=sys.stderr)
            return 1
    print(f"wrote {path}: {len(text)} chars, {len(data)} bytes")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
