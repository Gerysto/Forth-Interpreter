from antlr4 import *
from forthLexer import forthLexer
from forthParser import forthParser
from forthVisitor import forthVisitor

class EmptyStackError(RuntimeError):
    super

class TreeVisitor(forthVisitor):

    # Constructor del visitor:
    def __init__(self):
        self.call_stack = []
        self.tf = {}
        self.stack = []


    # Visitor d'un Número (l'afegeix a la pila)
    def visitNumero(self, ctx):
        [num] = list(ctx.getChildren())
        self.stack.append(int(num.getText()))
        return


    # Visitor de l'operador '.s' (mostra el contingut de la pila)
    def visitPrintStack(self, ctx):
        [printstack] = list(ctx.getChildren())
        print(self.stack)
        return


    # Vistor de l'operador '.' (desempila l'últim element i el mostra)
    def visitPop(self, ctx):
        [pop] = list(ctx.getChildren())
        
        if not self.stack: 
            raise EmptyStackError()
        
        print(self.stack.pop())
        return

    # Visitor de la crida a una funció (executa el seu codi intern)
    def visitCridaFuncio(self, ctx):
        [id_funcio] = list(ctx.getChildren())

        self.call_stack.append(id_funcio.getText())
        self.visit(self.tf[id_funcio.getText()])
        self.call_stack.pop()
        return
    
    # Visitor d'un Operador Aritmètic (+, -, *, /, mod): 
    # desempila els dos elements superiors de la pila i n'emmagatzema el resultat de l'operació.
    def visitOp(self, ctx):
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
        return

    # Visitor d'un operador relacional (<, >, <=, >=, ==, <>)
    def visitRel(self, ctx):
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

        return

    # A forth, les operacions booleanes es fan bit a bit
    # Això fa que si -1 = true i 0 = false, coincideixin
    # amb les operacions booleanes que fem servir normalment

    # Visitor d'un operador booleà (not, and, or): desempila els operands i fa push del resultat.
    def visitBool(self, ctx:forthParser.BoolContext):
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
            case 'and': self.stack.append(a&b)
            case 'or':  self.stack.append(a|b)
        
        return

    # Visitor d'una operació amb l'Stack:
    #      (swap, dup, over, rot, drop, 2swap, 2dup, 2over, 2drop)
    def visitStackOp(self, ctx):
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
                
        return
    
    # Visitor de la definició d'una funció: l'afegim a la taula de funcions (self.tf)
    def visitFunction(self, ctx):
        [DosPunts, id_funcio, block, PuntIComa] = list(ctx.getChildren())
        self.tf[id_funcio.getText()] = block
        return
    
    # Visitor de la paraula reservada 'recurse': fem una crida a la funció que ja s'està executant.
    def visitRecurse(self, ctx):
        [recurse] = list(ctx.getChildren())
        curr_func = self.call_stack[-1]
        self.visit(self.tf[curr_func])
        return
    
    # Visitor d'un 'if': en funció de la condició (emmagatzemada a la pila), escollim quin bloc de codi executar. 
    def visitConditional(self, ctx):
        l = list(ctx.getChildren())
        if len(l) == 3: 
            [IF, blockTrue, ENDIF] = l
            cond = self.stack.pop()

            if cond != 0 :
                self.visit(blockTrue)

        elif len(l) == 5:
            [IF, blockTrue, ELSE, blockFalse, ENDIF] = l
            cond = self.stack.pop()

            if cond != 0:
                self.visit(blockTrue)
            else:
                self.visit(blockFalse)
        
        return

def interpret(input: str):

    input_stream = InputStream(input)
    lexer = forthLexer(input_stream)
    lexer.removeErrorListeners()
    token_stream = CommonTokenStream(lexer)

    parser = forthParser(token_stream)
    parser.removeErrorListeners()
    tree = parser.root()

    if parser.getNumberOfSyntaxErrors() == 0:
        visitor = TreeVisitor()
        try:
            visitor.visit(tree)
        except ZeroDivisionError:
            print("Error: Intent de divisió entre zero!")
        except EmptyStackError as e:
            print("Error: Pila buida!")
        except Exception as e:
            print("Error: Excepció en temps d'execució!")
    else:
        print(parser.getNumberOfSyntaxErrors(), 'errors de sintaxi.')
        print(tree.toStringTree(recog=parser))
