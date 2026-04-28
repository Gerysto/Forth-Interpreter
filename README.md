# Pràctica LP: Mini Forth

**Autor:** Gerard Félez Guerrero (gerard.felez@estudiantat.upc.edu)

## Descripció
----
Aquest projecte és un interpret d'una versió reduïda del llenguatge de programació Forth, desenvolupat per la pràctica de l'assignatura _Llenguatges de Programació_. Les funcionalitats del llenguatge Forth implementades són les descrites al repositori amb l'enunciat de la pràctica: [repositori amb l'enunciat](
https://github.com/gebakx/lp-mini-forth?tab=readme-ov-file). Però també es cobreixen a l'apartat d'Implementació d'aquest document.


## Instal·lació
----
Per poder executar el codi de la pràctica, cal tenir instal·lat `python3` i la llibreria `antlr4`. En dispositius linux basats en _Debian_ o _Ubuntu_ es pot obtenir ANTLR4 seguint el procediment següent:

Instal·lació de python _pip_:

```bash
sudo apt install python3-pip
```

Instal·lació de python _venv_ (virtual environment):
```bash
sudo apt install python3-venv
```

Instal·lació d'`antlr4`:
```bash
python3 -m venv lp
source lp/bin/activate
pip install antlr4-tools
antlr4
pip install antlr4-python3-runtime==4.13.2
deactivate
```

En cas d'haver seguit aquest procediment, per poder executar el codi del projecte caldrà activar el virtual environment `lp` que acabem de crear.

```bash
source lp/bin/activate
```

## Utilització
-----
Un cop instal·lat el programari, per executar el codi només cal:

1. Generar els fitxers d'_antlr_:
   
    ```bash
    make antlr
    ```

2. Executar l'interpret de python fent:
   
    ```bash
    python3 -i forth.py
    ```
    o, simplement:
    ```bash
    make run
    ```

Un cop executat l'interpret de python, per executar un fragment de codi forth, només cal cridar, la funció `interpret` passant-li com a argument un `string` amb el fragment de codi a executar. Vegeu el següent exemple:

```python
>>> interpret('1 2 3 2 2 + .s')
[1, 2, 3, 4]
```

Si tens el codi forth emmagatzemat a un fitxer, pots llegir primer el fitxer i, a continuació, interpretar-ne els continguts:

```python
>>> file = open("factorial.fth", encoding="utf-8")
>>> contents = file.read()
>>> interpret(contents)
24
```

En l'exemple anterior, `factorial.fth` contenia el següent codi, que calcula `4! = 24` (extret de la documentació de la pràctica):

```forth
: faux dup rot * swap 1 - dup 2 < if drop else recurse endif ;
: factorial dup 2 < if drop 1 else dup 1 - faux endif ;
4 factorial .
```

## Jocs de prova
----
Aquest projecte inclou també un conjunt de jocs de prova implementats amb doctests de python. Vegeu el fitxer [test.txt](test.txt), que els conté.

Per executar-los, només cal escriure la comanda:

```bash
make test
```

Si tot va bé i els tests passen, l'_output_ hauria de ser buit. En cas contrari es mostraran els jocs de prova que hàgin fallat.

He dividit els jocs de prova en dues categories:

- **Proves genèriques:** Consta de diversos casos d'ús senzills però que combinen múltiples funcionalitats del llenguatge per garantir que quan aquestes es combinen, tot segueix funcionant. Els casos d'ús provats són:
  
  - Trobar el màxim d'una llista de naturals (acabada en -1)
  - Comptar els digits d'un nombre natural
  - Trobar N termes de la seqüència de fibonacci
  - Esbrinar si un nombre és primer (cercant fins l'arrel quadrada)

- **Proves concretes:** Es proven per separat totes les paraules `word` per verificar que el seu comportament individual sigui l'esperat. Aquí també s'inclouen les proves relacionades amb el control d'excepcions i errors. Algunes d'aquestes són extretes dels exemples de la documentació de la pràctica.

Aquests jocs de prova estàn pensats per garantir que, si qualsevol funcionalitat estiguès mal implementada, algun dels tests falli.

## Implementació
----
El codi del projecte està dividit en tres fitxers: 
- [forth.py](forth.py): Conté, únicament, la funció `interpret()`
- [forthTreeVisitor.py](forthTreeVisitor.py): Conté el codi del TreeVisitor per recòrrer l'arbre de sintaxi generat pel parser.
- [forth.g4](forth.g4): Conté les regles de la gramàtica del llenguatge.

#### Arquitectura general:

El flux d'execució és el següent:
1. **Anàlisi lèxic i sintàctic:** La funció `interpret()` reb el codi com un `string` i crea un `forthLexer` i un `forthParser`, per generar els tokens i l'arbre de sintàxi, respectivament. En cas que es detectin errors de sintàxi, s'informa a l'usuari.

2. **Execució:** En cas que l'ànalisi sigui correcte, es recorre l'arbre de sintàxi amb un TreeVisitor que manté la següent informació:
      - `stack`: Pila principal on forth emmagatzema les dades (nombres enters)
      - `tf`: taula de funcions (diccionari que associa els noms de les funcions amb els seus blocs d'execució).
      - `call_stack`: Una pila de crides per gestionar les funcions i la recursivitat.

#### Operacions suportades:

- **Mostrar la pila**: `.` i `.s`
`.` permet extreure i mostrar el cim de la pila i `.s` mostra el contingut de la pila sencera (sense modificar-la).

- **Aritmètics:** `+`, `-`, `*`, `/`, `mod`
Consumeixen dos operands de la pila i hi insereixen el resultat. La divisió és entera (//).

- **Relacionals:** `<`, `>`, `<=`, `>=`, `==`, `<>`
Comparen dos valors i deixen a la pila -1 (cert) o 0 (fals), d’acord amb la convenció de Forth.

- **Booleans:** `not`, `and`, `or`
Operen a nivell de bits, aprofitant que -1 i 0 representen cert i fals respectivament (aquesta ha estat una decisió de disseny).

- **Operacions de pila:** 
`swap`, `dup`, `over`, `rot`, `drop` i les seves variants `2swap`, `2dup`, `2over`, `2drop`.
Permeten reordenar, duplicar o eliminar elements propers al cim de la pila.

#### Funcions i control de flux:

- **Definició de funcions:**
Les funcions es defineixen amb l'estructura `:` `nom_funcio` `cos (codi)` `;`. El visitor n'emmagatzema el cos a la taula de funcions (tf) indexat amb el nom de la funció (sense executar-la en el moment de la definició).

- **Crida de funcions:**
Quan es fa una crida a funció, s'executa el bloc de codi emmagatzemat al diccionari `tf` indexant amb el nom de la funció cridada. La pila `call_stack` permet controlar les crides actives.

- **Recursivitat:**
La paraula reservada `recurse` executa de nou la funció actual, (esbrinem quina és mirant el `call_stack`).

- **Condicionals:**
Es suporten `if … endif` i `if … else … endif`.
La condició es llegeix de la pila i un valor diferent de zero s’interpreta com a cert, mentre que un valor igual a zero s'interpreta com a fals.

#### Gramàtica:

A continuació es descriu la gramàtica del llenguatge (que es pot trobar al fitxer [forth.g4](forth.g4)).

El símbol inicial és `root`, que permet definir funcions `function` i executar paraules `words` que actuen sobre la pila.

He distingit 8 tipus de paraules:

- `numero`: nombres enters que s’emmagatzemen a la pila,
- `operador`: operadors aritmètics (`+`, `-`, ...),
- `relacional`: operadors relacionals (`<`, `>`, ...),
- `boolea`: operadors entre booleans (`and`, `or`, `not`)
- `manipulacioStack`: operacions de manipulació de la pila (`rot`, `dup`, ...),
- `pop`: Extreure el cim de la pila i mostrar-lo `.`
- `printStack`: Mostrar els consinguts de la pila `.s`
- `cridaFuncio`: És un identificador `ID` format per una o més lletres majúscules o minúscules.

Pel que fa a les definicions de funcions, aquestes segueixen la sintaxi: 

```
function : ':' ID block ';' ;
```

on `block` és un conjunt de `statements`. Cadascun dels quals pot ser:
- una paraula `word`
- un condicional `conditional`
- una crida recursiva `recurse`

Això permet que la paraula `recurse` i les estructures condicionals `if..else..endif`només es puguin fer servir dins de funcions (altrament es consideraria un error sintàctic).

També tinc les regles bàsiques per definir què és un numero `NUM` (una seqüència de digits que pot començar pel signe `-`), què és un identificador `ID` (una seqüència de nombres i/o lletres minúscules i/o majúscules), caràcters a ignorar (com ara espais, tabuladors o salts de línia) i comentaris (que també s'ignoren).

Per acabar, al final del fitxer de la gramàtica, he afegit una regla `LEXICAL_ERROR` que permet que el parseig no acabi després de trobar el primer error lèxic. D'aquesta manera, en cas de tenir més d'un error, es mostraran tots (no només el primer).

## Decisions de disseny
----
Durant l'elaboració del projecte, he hagut de prendre diverses decisions pel meu compte allà on la documentació de la pràctica no especificava el funcionament exacte de certes situacions.

- **Operacions booleanes:** A la pràctica s'explica que, a Forth els booleans `cert` i `fals` es codifiquen com `-1` i `0`, respectivament. Si més no, no s'especifica què ha de passar quan s'intenta aplicar una operació booleana com `and`, `or` o `not` sobre qualsevol altre valor enter. Investigant una mica, he trobat que es van escollir els valors `-1` i `0` per fer que les operacions amb booleans es poguèssin implementar com a operacions bit-a-bit i, és per aquesta raó que jo ho he implementat així.

- **Recursivitat:** Per la forma com he implementat les crides a funcions, es pot fer recursivitat sense utilitzar la paraula reservada `recurse`. Es pot cridar directament a una funció des del seu propi cos. Això s'allunya del funcionament clàssic de _Forth_, però trobo que és la forma més elegant de fer-ho utilitzant les eines d'antlr4.
  
- **Gramàtica dels condicionals:** A la documentació s’especifica la sintaxi dels condicionals com
   `condició if codi_cert else codi_fals endif`, si més no, jo he optat per interpretar que l'expressió de la condició no forma part de la gramàtica de l'`if`, sinó que el seu resultat ja es troba prèviament a la pila en el moment d'avaluar el condicional. Aquesta decisió aporta una major flexibilitat, ja que permet, per exemple, calcular la condició amb antelació o reutilitzar valors ja presents a la pila abans d’entrar en una funció que contingui un `if`.