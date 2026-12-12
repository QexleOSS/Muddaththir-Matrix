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
    write_hex(HERE / "basmala.hex", letters(verify.BASMALA))
    write_hex(HERE / "sura50.hex", letters(verify.sura_text(c, 50, opening=False)))
    write_hex(HERE / "sura42.hex", letters(verify.sura_text(c, 42, opening=False)))


if __name__ == "__main__":
    main()
