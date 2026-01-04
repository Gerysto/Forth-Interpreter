from antlr4 import *
from forthLexer import forthLexer
from forthParser import forthParser
from forthTreeVisitor import TreeVisitor
from forthTreeVisitor import EmptyStackError

def interpret(codi_font: str):
    """
    Interpreta i executa el codi Forth donat com a string.

    Mostra missatges d'error en cas d'errors de sintaxi
    o d'execució.
    """
    input_stream = InputStream(codi_font)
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
        except EmptyStackError:
            print("Error: Pila buida!")
        except Exception as e:
            print("Error: Excepció en temps d'execució!", e)
    else:
        print(parser.getNumberOfSyntaxErrors(), 'errors de sintaxi.')
        print(tree.toStringTree(recog=parser))
