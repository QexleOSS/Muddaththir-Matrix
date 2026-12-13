#!/usr/bin/env python3
"""Generate 16-bit letter ROMs for the Verilog 19-counter demo."""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import verify


def letters(text: str) -> list[str]:
    return [ch for ch in verify.rasm(text) if "\u0621" <= ch <= "\u064a"]


def write_hex(path: Path, chars: list[str]) -> None:
    path.write_text("".join(f"{ord(ch):04x}\n" for ch in chars), encoding="ascii")
    print(f"{path.name}: {len(chars)} letters")


def main() -> None:
    c = verify.load_corpus()
    for claim in verify.gated_claims():
        write_hex(
            HERE / f"{claim['id']}.hex",
            letters(verify.gated_claim_text(c, claim)),
        )


if __name__ == "__main__":
    main()
