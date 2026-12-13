.PHONY: check export test prolog matrix html hardware fetch clean

check: export test prolog matrix html hardware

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

hardware: export
	sh hardware/run.sh
	python3 proof/gen_lean.py
	lean proof/Proof.lean

fetch:
	sh data/fetch.sh

clean:
	rm -f quran.pl claims.pl data/matrix.json index.html data/verses.json
	rm -f hardware/*.hex hardware/sim
	rm -f proof/*.olean proof/*.ilean
