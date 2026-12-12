#!/usr/bin/env python3
"""Check numeric claims about the Quran's 19 pattern against a public text.

This harness tests each published count against the text in front of it. It
settles nothing about prophethood or revelation. Given a text and counting
rules, it reports whether the counts hold.

The default corpus is Tanzil's Simple Clean text (Hafs numbering, 6236
numbered verses). Pass a different Tanzil-format text with --text to test
edition sensitivity; see README.md.
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DEFAULT_TEXT = DATA / "quran-simple-clean.txt.gz"
DEFAULT_META = DATA / "suras.tsv"
BASMALA = "بسم الله الرحمن الرحيم"
N_SURAS = 114
N_VERSES = 6236

CLAIMS_PATH = DATA / "claims.json"
_CLAIMS_DOC = json.loads(CLAIMS_PATH.read_text(encoding="utf-8"))
INITIALS: dict[int, tuple[str, str]] = {
    int(k): (v["arabic"], v["label"]) for k, v in _CLAIMS_DOC["initials"].items()
}
CLAIMS: list[dict] = _CLAIMS_DOC["claims"]


def read_lines(path: Path) -> list[str]:
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as f:
            return f.read().splitlines()
    return path.read_text(encoding="utf-8").splitlines()


def rasm(text: str) -> str:
    """Strip Quranic marks and normalise the letter skeleton for counting."""
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.replace("\u0640", "")  # tatweel
    text = re.sub("[أإآٱ]", "ا", text)
    return text.replace("ى", "ي")


def letters(text: str) -> list[str]:
    return [ch for ch in rasm(text) if "\u0621" <= ch <= "\u064a"]


def letter_count(text: str) -> int:
    return len(letters(text))


def word_count(text: str) -> int:
    return len(rasm(text).split())


def tokens_containing(text: str, fragment: str) -> int:
    return sum(1 for token in rasm(text).split() if fragment in token)


@dataclass
class Corpus:
    suras: list[list[str]]  # 1-based; index 0 unused
    tnames: dict[int, str]
    prefixed: set[int]  # suras whose opening basmala was stripped

    def text(self, openings: bool = False) -> str:
        """All verses, optionally re-inserting the 112 opening basmalas."""
        parts: list[str] = []
        for n in range(1, N_SURAS + 1):
            if openings and n not in (1, 9):
                parts.append(BASMALA)
            parts.extend(self.suras[n])
        return " ".join(parts)


def load_corpus(
    text_path: Path = DEFAULT_TEXT, meta_path: Path = DEFAULT_META
) -> Corpus:
    meta = [line.split("\t") for line in read_lines(meta_path)]
    assert meta[0] == ["index", "ayas", "start", "tname"], meta[0]
    rows = [(int(a), int(b), int(c), d) for a, b, c, d in meta[1:] if a]
    assert len(rows) == N_SURAS, len(rows)
    assert sum(ayas for _, ayas, _, _ in rows) == N_VERSES

    lines = read_lines(text_path)
    assert len(lines) >= N_VERSES, len(lines)

    suras: list[list[str]] = [[] for _ in range(N_SURAS + 1)]
    tnames: dict[int, str] = {}
    prefixed: set[int] = set()
    pos = 0
    for idx, ayas, start, tname in rows:
        assert idx == len(tnames) + 1, (idx, len(tnames) + 1)
        assert start == pos, (idx, start, pos)
        assert ayas > 0
        tnames[idx] = tname
        for j in range(ayas):
            t = lines[start + j]
            if idx not in (1, 9) and j == 0 and t.startswith(BASMALA):
                t = t[len(BASMALA) :].lstrip()
                prefixed.add(idx)
            suras[idx].append(t)
        pos += ayas
    assert pos == N_VERSES
    assert prefixed == set(range(2, N_SURAS + 1)) - {9}, sorted(prefixed)

    c = Corpus(suras, tnames, prefixed)
    # Data self-checks: a corrupted corpus stops the run at the first mismatch.
    assert len(letters(BASMALA)) == 19
    assert rasm(c.text()).count(rasm(BASMALA)) == 2  # 1:1 and 27:30
    return c


def sura_text(c: Corpus, n: int, opening: bool = True) -> str:
    text = " ".join(c.suras[n])
    if opening and n not in (1, 9):
        text = BASMALA + " " + text
    return text


def initials_total(c: Corpus, n: int, opening: bool = True) -> int:
    text = rasm(sura_text(c, n, opening))
    return sum(text.count(ch) for ch in INITIALS[n][0])


def hm_total(c: Corpus, n: int, opening: bool = True) -> int:
    text = rasm(sura_text(c, n, opening))
    return text.count("ح") + text.count("م")


@dataclass
class Row:
    check: str
    observed: str
    expected: str
    verdict: str
    note: str = ""


def verdict(ok: bool | None) -> str:
    return "PASS" if ok is True else "FAIL" if ok is False else "—"


def scope_text(c: Corpus, scope: dict, opening: bool = False) -> str:
    kind = scope["kind"]
    if kind == "quran":
        return c.text(openings=opening)
    if kind == "basmala":
        return BASMALA
    if kind == "sura":
        return sura_text(c, scope["n"], opening=opening)
    if kind == "verses":
        s, a1, a2 = scope["sura"], scope["from"], scope["to"]
        text = " ".join(c.suras[s][a1 - 1 : a2])
        if opening and s not in (1, 9) and a1 == 1:
            text = BASMALA + " " + text
        return text
    raise ValueError(f"unknown scope: {scope}")


def measure(c: Corpus, scope: dict, metric: dict) -> int:
    """Reference measurement. The Prolog matrix searches the convention space."""
    kind = metric["kind"]
    if kind == "basmala_letters":
        return letter_count(BASMALA)
    if kind == "suras":
        return N_SURAS
    if kind == "basmala_occurrences":
        return len(c.prefixed) + 2
    if kind == "gap_sum":
        return sum(range(9, 28))
    if kind == "verses":
        if scope["kind"] == "sura":
            return len(c.suras[scope["n"]])
        if scope["kind"] == "verses":
            return scope["to"] - scope["from"] + 1
        raise ValueError(f"verses on scope {scope}")
    if kind == "letters":
        return letter_count(scope_text(c, scope, opening=False))
    if kind == "words":
        return word_count(scope_text(c, scope, opening=False))
    if kind == "initials":
        if scope["kind"] != "sura":
            raise ValueError(f"initials on scope {scope}")
        return initials_total(c, scope["n"])
    if kind == "letter":
        if scope["kind"] != "sura":
            raise ValueError(f"letter on scope {scope}")
        return rasm(sura_text(c, scope["n"], opening=True)).count(metric["char"])
    if kind == "word":
        if scope["kind"] != "quran":
            raise ValueError(f"word on scope {scope}")
        return tokens_containing(c.text(openings=False), metric["fragment"])
    raise ValueError(f"unknown metric: {metric}")


def claim_rows(c: Corpus) -> list[Row]:
    rows: list[Row] = []
    for claim in CLAIMS:
        observed = measure(c, claim["scope"], claim["metric"])
        target = claim["target"]
        note = claim["id"]
        if claim["metric"]["kind"] == "word":
            note += f" (tokens containing {claim['metric']['fragment']})"
        rows.append(
            Row(
                claim["source"],
                f"{observed:,}",
                f"{target:,}",
                verdict(observed == target),
                note,
            )
        )
    return rows


def print_table(title: str, headers: list[str], rows: list[Row]) -> None:
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(
            (row.check, row.observed, row.expected, row.verdict, row.note)
        ):
            widths[i] = max(widths[i], len(str(cell)))
    line = "  ".join(h.ljust(w) for h, w in zip(headers, widths))
    print(title)
    print(line)
    print("-" * len(line))
    for row in rows:
        cells = (row.check, row.observed, row.expected, row.verdict, row.note)
        print("  ".join(str(cell).ljust(w) for cell, w in zip(cells, widths)))
    print()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--text",
        type=Path,
        default=DEFAULT_TEXT,
        help="Tanzil-format text (.txt or .txt.gz)",
    )
    parser.add_argument(
        "--meta", type=Path, default=DEFAULT_META, help="suras.tsv metadata"
    )
    parser.add_argument(
        "--strict", action="store_true", help="exit 1 if any checked claim fails"
    )
    args = parser.parse_args(argv)

    c = load_corpus(args.text, args.meta)
    rows = claim_rows(c)

    print("Quran 19 pattern: claim matrix")
    print(f"Corpus: {args.text.name} ({N_VERSES:,} numbered verses, {N_SURAS} suras)")
    print(
        "Reference convention: intact text; initials and single-letter claims include"
    )
    print("the opening basmala; bulk letters and words exclude it; marks stripped;")
    print("hamza-alif -> alif; alef maqsura -> ya")
    print("The Prolog matrix searches all 16 conventions; this is the reference view.")
    print()

    print_table("CLAIMS", ["Claim", "Observed", "Target", "Verdict", "Note"], rows)

    passed = sum(1 for r in rows if r.verdict == "PASS")
    failed = sum(1 for r in rows if r.verdict == "FAIL")
    print(f"Summary: {passed} pass, {failed} fail")
    print()
    print("Read the README before drawing conclusions: counts depend on text edition,")
    print("normalisation, whether the basmala is included, and how words are split.")
    print("Use --text to test a different Tanzil-format corpus.")

    if args.strict and failed:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
