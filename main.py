#!/usr/bin/env python3
"""Write one next-price BTC call to an absolute entry.txt path."""

import os

DEFAULT_OUTPUT_DIR = "/output"
# Revised: shorter single path, crash-aftermath defense, invalidate after the claim.
CALL = (
    "BTC dip-tests 42000 then bounces toward 45000 within 48h; "
    "buyers defend the hole under 46k and hold 42k. "
    "Daily close under 41000 invalidates."
)


def entry_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    if not os.path.isabs(directory):
        raise SystemExit("MAKEFUN_OUTPUT_DIR must be an absolute path")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    text = " ".join(CALL.split())
    if not text or text.isspace():
        raise SystemExit("call is empty")
    if len(text) > 160:
        raise SystemExit(f"call exceeds 160 characters: {len(text)}")
    path = entry_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
