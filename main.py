# SPDX-License-Identifier: MIT
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

Writes a single sharp ETH call for the next trading day to
/output/entry.txt. The call is baked in as a constant: no network,
no randomness, no input files — the same bytes on every run.

The call (155 characters, one sentence):
  direction  — ETH grinds higher, toward $1,480 tomorrow
  catalyst   — the rebound from Saturday's $1,327 low extends into
               the FOMC decision (9 Dec; CPI follows 10 Dec)
  invalidation — a daily close below $1,405 kills the call

Facts behind the numbers (live, 9 Dec 2026 ~07:12 WIB):
  ETH ~$1,433 (Finnhub $1,428.95, 8 Dec ~23:58 UTC); 24h range
  $1,406–$1,467; 24h -1.4%; 7-day -14%; 6 Dec low $1,327.04;
  7 Dec high $1,518.35. Target $1,480 sits above the 24h high
  ($1,467) and below the 7 Dec high ($1,518); invalidation $1,405
  sits just under the 24h low ($1,406).
"""

import os

CALL = (
    "Ethereum grinds toward $1,480 tomorrow as the rebound from "
    "Saturday's $1,327 low extends into the FOMC decision; "
    "a daily close below $1,405 kills the call."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the kit requires UTF-8 text of 1 to 240 characters,
    # one or two sentences, not only white space.
    assert CALL, "call must not be empty"
    assert CALL.strip(), "call must not be only white space"
    assert len(CALL) <= 240, "call exceeds the 240-character limit"
    assert all(ord(ch) < 128 for ch in CALL), "call must be ASCII"
    assert CALL.count(".") >= 1, "call must contain a sentence"
    assert CALL.count(".") <= 2, "call must be at most two sentences"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)

    # Read-back verification: the file on disk must match the
    # baked-in call byte for byte, or the run fails loudly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == CALL, "entry.txt does not match the call"
    assert len(written) == len(CALL) == 155, "entry length mismatch"


if __name__ == "__main__":
    main()
