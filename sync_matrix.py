#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MATRIX = ROOT / "data" / "matrix.json"
PAGE = ROOT / "index.html"
SCRIPT = re.compile(
    r'(<script id="matrix-data" type="application/json">).*?(</script>)', re.S
)


def render(page: str) -> str:
    matrix = json.dumps(
        json.loads(MATRIX.read_text(encoding="utf-8")),
        ensure_ascii=False,
        separators=(",", ":"),
    )
    if "</script" in matrix.lower():
        raise SystemExit("matrix.json contains a script close tag")
    html, count = SCRIPT.subn(lambda m: m.group(1) + matrix + m.group(2), page)
    if count != 1:
        raise SystemExit("matrix-data script tag not found in index.html")
    return html


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check", action="store_true", help="fail if index.html is stale"
    )
    args = parser.parse_args(argv)
    page = PAGE.read_text(encoding="utf-8")
    html = render(page)
    if args.check:
        if page != html:
            print("index.html is stale; run python3 sync_matrix.py", file=sys.stderr)
            return 1
        print("index.html is up to date")
        return 0
    PAGE.write_text(html, encoding="utf-8")
    print(f"updated {PAGE} ({PAGE.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
