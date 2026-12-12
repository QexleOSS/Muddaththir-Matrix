#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"

python3 gen_rom.py
iverilog -g2012 -o sim counter.v tb_counter.v

run() {
	file=$1
	all=$2
	expect=$3
	label=$4
	n=$(wc -l <"$file")
	vvp sim +FILE="$file" +ALL="$all" +EXPECT="$expect" +N="$n" +LABEL="$label"
}

run basmala.hex 1 19 basmala
run sura50.hex 0 57 sura50_qaf
run sura42.hex 0 57 sura42_qaf
