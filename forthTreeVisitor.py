from antlr4 import *
from forthVisitor import forthVisitor

class EmptyStackError(RuntimeError):
    """
    Excepció llançada quan s'intenta operar sobre la pila
    i no hi ha suficients elements.
    """
    pass

class TreeVisitor(forthVisitor):
    """
    Visitor principal de l'arbre sintàctic de Forth.

    Implementa l'execució del llenguatge mitjançant una pila,
    una taula de funcions i una pila de crides.
    """

    def __init__(self):
        """
        Inicialitza les estructures internes del visitor:
        - stack: pila principal d'execució
        - tf: taula de funcions definides
        - call_stack: pila de crides a funcions
        """
        self.call_stack = []
        self.tf = {}
        self.stack = []

    def visitNumero(self, ctx):
        """
        Processa un literal numèric.

        Afegeix el número corresponent a la pila.
        """
        [num] = list(ctx.getChildren())
        self.stack.append(int(num.getText()))

    def visitPrintStack(self, ctx):
        """
        Processa l'operador '.s'.

        Mostra el contingut actual de la pila.
        """
        [print_stack] = list(ctx.getChildren())
        print(self.stack)

    def visitPop(self, ctx):
        """
        Processa l'operador '.'.

        Desempila l'últim element de la pila i el mostra per pantalla.

        Llença EmptyStackError si la pila és buida.
        """
        [pop] = list(ctx.getChildren())
        
        if not self.stack: 
            raise EmptyStackError()
        
        print(self.stack.pop())

    def visitCridaFuncio(self, ctx):
        """
        Processa una crida a una funció definida per l'usuari.

        Desa la funció actual a la pila de crides, executa el seu bloc
        i la retira un cop finalitzada.
        """
        [id_funcio] = list(ctx.getChildren())

        self.call_stack.append(id_funcio.getText())
        self.visit(self.tf[id_funcio.getText()])
        self.call_stack.pop()
    
    def visitOp(self, ctx):
        """
        Processa un operador aritmètic.

        Desempila dos valors de la pila, aplica l'operació
        (+, -, *, /, mod) i emmagatzema el resultat.

        Llença EmptyStackError si no hi ha prou operands.
        """
        [operador] = list(ctx.getChildren())
        str_op = operador.getText()

        if len(self.stack) < 2: raise EmptyStackError()
        
        [a, b] = self.stack[-2:]
        del self.stack[-2:]
        
        match str_op:
            case '+':
                res = a + b
            case '-':
                res = a - b
            case '*':
                res = a * b
            case '/':
                res = a // b
            case 'mod':
                res = a % b
        
        self.stack.append(res)

    def visitRel(self, ctx):
        """
        Processa un operador relacional.

        Compara dos valors de la pila i emmagatzema:
        - -1 si la condició és certa
        - 0 si és falsa

        Llença EmptyStackError si no hi ha prou operands.
        """

        [op] = list(ctx.getChildren())
        
        if len(self.stack) < 2: raise EmptyStackError()
        
        [a, b] = self.stack[-2:]
        del self.stack[-2:]
        
        match op.getText():
            case '<':
                res = a < b
            case '>':
                res = a > b
            case '<=':
                res = a <= b
            case '>=':
                res = a >= b
            case '==':
                res = a == b
            case '<>':
                res = a != b
        
        if res:
            self.stack.append(-1)
        else:
            self.stack.append(0)

    def visitBool(self, ctx):
        """
        Processa un operador booleà.

        Implementa les operacions 'not', 'and' i 'or'
        de manera bit a bit, seguint la semàntica de Forth.
        (ja que és equivalent a les operacions booleanes amb -1 i 0)

        Llença EmptyStackError si no hi ha prou operands.
        """

        [op] = list(ctx.getChildren())
        
        # Si és un 'not' només agafa un paràmetre:
        if op.getText() == 'not':
            if len(self.stack) < 1: raise EmptyStackError()
            val = self.stack.pop()
            self.stack.append(~val)
            return
        
        # Altrament, ha d'agafar dos paràmetres (a, b):
        if len(self.stack) < 2: raise EmptyStackError()

        [a, b] = self.stack[-2:]
        del self.stack[-2:]

        match op.getText(): 
            case 'and': self.stack.append(a & b)
            case 'or':  self.stack.append(a | b)

    def visitStackOp(self, ctx):
        """
        Processa una operació de manipulació de la pila.

        Operacions suportades:
        swap, dup, over, rot, drop,
        2swap, 2dup, 2over, 2drop

        Llença EmptyStackError si la pila no conté
        els elements necessaris.
        """

        [op] = list(ctx.getChildren())
        str_op = op.getText()
        
        match str_op:
            case 'swap':
                if len(self.stack) < 2: raise EmptyStackError()

                [a, b] = self.stack[-2:]
                del self.stack[-2:]
                self.stack = self.stack + [b, a]

            case '2swap':
                if len(self.stack) < 4: raise EmptyStackError()

                [a1, a2, b1, b2] = self.stack[-4:]
                del self.stack[-4:]
                self.stack = self.stack + [b1, b2, a1, a2]

            case 'dup':
                if len(self.stack) < 1: raise EmptyStackError()
                self.stack.append(self.stack[-1])

            case '2dup':
                if len(self.stack) < 2: raise EmptyStackError()
                self.stack = self.stack + self.stack[-2:]
            
            case 'over':
                if len(self.stack) < 2: raise EmptyStackError()
                self.stack.append(self.stack[-2])
            
            case '2over':
                if len(self.stack) < 4: raise EmptyStackError()
                self.stack = self.stack + self.stack[-4:-2]
            
            case 'rot':
                if len(self.stack) < 3: raise EmptyStackError()
                [a,b,c] = self.stack[-3:]
                del self.stack[-3:]
                self.stack = self.stack + [b,c,a]

            case 'drop':
                if len(self.stack) < 1: raise EmptyStackError()
                self.stack.pop()

            case '2drop':
                if len(self.stack) < 2: raise EmptyStackError()
                del self.stack[-2:]
    
    
    def visitFunction(self, ctx):
        """
        Processa la definició d'una funció.

        Emmagatzema el bloc de codi associat a l'identificador
        dins la taula de funcions utilitzant l'identificador com a clau.
        """
        [dos_punts, id_funcio, block, punt_i_coma] = list(ctx.getChildren())
        self.tf[id_funcio.getText()] = block
    
    # Visitor de la paraula reservada 'recurse': fem una crida a la funció que ja s'està executant.
    def visitRecurse(self, ctx):
        """
        Processa la paraula reservada 'recurse'.

        Torna a executar la funció que s'està executant actualment.
        """
        [recurse] = list(ctx.getChildren())
        curr_func = self.call_stack[-1]
        self.visit(self.tf[curr_func])
    
    # Visitor d'un 'if': en funció de la condició (emmagatzemada a la pila), escollim quin bloc de codi executar. 
    def visitConditional(self, ctx):
        """
        Processa una estructura condicional 'if'.

        Avalua la condició emmagatzemada a la pila i
        executa el bloc corresponent (if o else).

        Llença EmptyStackError si la pila és buida.
        """
        l = list(ctx.getChildren())
        if (len(self.stack) < 1): raise EmptyStackError
        
        if len(l) == 3: 
            [IF, block_true, ENDIF] = l
            cond = self.stack.pop()

            if cond != 0:
                self.visit(block_true)

        elif len(l) == 5:
            [IF, block_true, ELSE, block_false, ENDIF] = l
            cond = self.stack.pop()

            if cond != 0:
                self.visit(block_true)
            else:
                self.visit(block_false)
