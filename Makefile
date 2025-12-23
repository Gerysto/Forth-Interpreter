test:
	python3 forth.py > sample.out
	diff sample.out tests/output.txt