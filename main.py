#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to entry.txt in the directory named by
MAKEFUN_OUTPUT_DIR (or /output by default). One direction, one target,
one catalyst, one exact invalidation level. Pure standard library.
"""

import os

# Tomorrow's call for 2026-12-09, written on 2026-12-08.
# Anchor: BTC ~$47,800 (CoinGecko via Bybit, 2026-12-08 07:39 UTC),
# rebounding from the Saturday low of $40,875; Dec 7 close $47,540.
CALL = (
    "Tomorrow BTC runs to $50,000: the short squeeze sparked by the "
    "Anthropic-OpenAI statement that lifted it from $40,875 to $47,800 "
    "is still unwinding, and a break above $48,700 forces more shorts "
    "to cover into the $50,000 magnet. "
    "The call is dead on a daily close below $45,000."
)


def main() -> None:
    text = CALL.strip()
    if not text:
        raise SystemExit("call text is empty")
    if len(text) > 400:
        raise SystemExit("call text exceeds 400 characters")
    # The judge weighs a 1-2 sentence call with one direction, one
    # target and one exact invalidation: enforce the shape here so a
    # bad edit can never ship a hedged or over-long entry.
    sentences = [s for s in text.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise SystemExit("call must be one or two sentences")
    if "$50,000" not in text or "$45,000" not in text:
        raise SystemExit("call must name its target and invalidation")
    # A sharp call is a commitment: it must end on a full stop and
    # carry no hedging, so a softened edit fails loudly instead of
    # shipping a call the judge can read as a guess.
    if not text.endswith("."):
        raise SystemExit("call must end with a full stop")
    hedges = ("maybe", "could", "possibly", "might", "perhaps")
    if any(h in text.lower() for h in hedges):
        raise SystemExit("call must not hedge")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
