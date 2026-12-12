.PHONY: check export test prolog matrix html hardware fetch clean

check: export test prolog matrix html

export:
	perl export.pl

test: export
	python3 verify.py
	python3 -m unittest discover -s tests

prolog: export
	swipl -q -g main -t halt matrix.pl

matrix: export
	swipl -q -g write_matrix_json -t halt matrix.pl

html: matrix
	python3 sync_matrix.py
	python3 sync_matrix.py --check

hardware:
	nix-shell -p iverilog --run "sh hardware/run.sh"
	nix-shell -p lean --run "lean proof/Proof.lean"

fetch:
	sh data/fetch.sh

clean:
	rm -f quran.pl claims.pl data/matrix.json index.html
	rm -f hardware/*.hex hardware/sim
	rm -f proof/*.olean proof/*.ilean
