#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"

url='https://tanzil.net/pub/download/index.php?quranType=simple-clean&outType=txt&agree=true'
sha='2559f385c725bfd8bab095d2bf08395b74bc5bacaa0c3825eaf159ae018027af'

tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT

curl -fsSL "$url" -o "$tmp"
printf '%s  %s\n' "$sha" "$tmp" | sha256sum -c -
gzip -9 -n -c "$tmp" >quran-simple-clean.txt.gz
echo "wrote quran-simple-clean.txt.gz"
