: faux dup rot * swap 1 - dup 2 < if drop else recurse endif ;
: factorial dup 2 < if drop 1 else dup 1 - faux endif ;
4 factorial .