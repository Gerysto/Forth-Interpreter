antlr:
	antlr4 -Dlanguage=Python3 -no-listener -visitor forth.g4
run:
	python3 -i forth.py
test:
	python3 -m doctest test.txt