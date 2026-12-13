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
	match=$5
	n=$(wc -l <"$file")
	vvp sim +FILE="$file" +ALL="$all" +EXPECT="$expect" +N="$n" +LABEL="$label" +MATCH="$match"
}

# Claims from verify.gated_claims: file, count-all, target, label, match
# codepoint (1602 = ق; ignored in count-all mode).
run basmala_letters.hex 1 19 basmala_letters 0
run qaf_50.hex 0 57 qaf_50 1602
run qaf_42.hex 0 57 qaf_42 1602
run sura110_first_letters.hex 1 19 sura110_first_letters 0
