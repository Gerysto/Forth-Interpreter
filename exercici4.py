from antlr4 import *
from exprsLexer import exprsLexer
from exprsParser import exprsParser
from exprsVisitor import exprsVisitor

class TreeVisitor(exprsVisitor):

    def __init__(self):
        self.tf = {}
        self.stack = []
    
    # Visit a parse tree produced by exprsParser#function.
    def visitFunction(self, ctx):
        [function_, ID_, _, l_par ,_, bloc, end_] = list(ctx.getChildren())

        d = {}
        d['params'] = self.visit(l_par)
        d['ctx'] = bloc
        self.tf[ID_] = d
        return 

    def visitLpar(self, ctx):
        lparams = list(ctx.getChildren())
        l = []
        for id in lparams:
            if (id.getText() == ','): continue
            l.append(id.getText())
        return l            
    
        # Visit a parse tree produced by exprsParser#lparcall.
    def visitLparcall(self, ctx):
        l = list(ctx.getText())
        


    def visitRoot(self, ctx:exprsParser.RootContext):
        return self.visitChildren(ctx)

    def visitDefinicions(self, ctx):
        listDefs = list(ctx.getChildren())
        for d in listDefs:
            self.visit(d)
    
    # Visit a parse tree produced by exprsParser#instruccions.
    def visitInstruccions(self, ctx):
        [bloc, EOF] = list(ctx.getChildren())
        self.visit(bloc)
        return
    
    def visitBloc(self, ctx):
        l = list(ctx.getChildren())
        for child in l:
            self.visit(child)

    def visitAssignacio(self, ctx):
        [id, op, expr] = list(ctx.getChildren())
        self.ts[id.getText()] = self.visit(expr)

    def visitWrite(self, ctx):
        [op, expr] = list(ctx.getChildren())
        print(self.visit(expr))

    def visitId(self, ctx):
        [id] = list(ctx.getChildren())
        # print("Key: ", id.getText())
        return self.ts[id.getText()]

    # Visit a parse tree produced by exprsParser#numero.
    def visitNumero(self, ctx):
        [numero] = list(ctx.getChildren())
        return int(numero.getText())
    

    # Visit a parse tree produced by exprsParser#sumsub.
    def visitSumsub(self, ctx):
        [expressio1, operador, expressio2] = list(ctx.getChildren())
           
    
        x = self.visit(expressio1)
        y = self.visit(expressio2)


        if operador.getText() == '+':
            return x+y
        elif operador.getText() == '-':
            return x-y

    # Visit a parse tree produced by exprsParser#pow.
    def visitPow(self, ctx):
        [expressio1, operador, expressio2] = list(ctx.getChildren())

        x = self.visit(expressio1)
        y = self.visit(expressio2)
        return x**y


    # Visit a parse tree produced by exprsParser#muldiv.
    def visitMuldiv(self, ctx):
        [expressio1, operador, expressio2] = list(ctx.getChildren())

        x = self.visit(expressio1)
        y = self.visit(expressio2)

        if operador.getText() == '*':
            return x*y
        else: 
            return x/y

    def visitIf(self, ctx) :
        [op, condicio, opThen, bloc, opEnd] = list(ctx.getChildren())
        
        bolea = self.visit(condicio)
        if bolea :
            self.visit(bloc)
        
    def visitRelational(self, ctx) :
        [expr1, op, expr2] = list(ctx.getChildren())
        
        x = self.visit(expr1)
        y = self.visit(expr2)
        
        if op.getText() == '<':
            return x < y
        elif op.getText() == '<=':
            return x <= y
        elif op.getText() == '>':
            return x > y
        else:
            return x >= y
    
    def visitEquality(self, ctx) :
        [expr1, op, expr2] = list(ctx.getChildren())

        x = self.visit(expr1)
        y = self.visit(expr2)

        if op.getText() == '==':
            return x == y
        else:
            return x != y
    
    def visitTruefalse(self, ctx) :
        [val] = list(ctx.getChildren())
        if val.getText() == 'true':
            return True
        else:
            return False

    def visitWhile(self, ctx) :
        [while_, cond, do_, bloc, end_] = list(ctx.getChildren())
        bolea = self.visit(cond)
        while (bolea):
            self.visit(bloc)
            bolea = self.visit(cond)
    

    # Visit a parse tree produced by exprsParser#root.
    def visitRoot(self, ctx):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#bloc.
    def visitBloc(self, ctx):
        l = list(ctx.getChildren())
        for child in l:
            self.visit(child)

    # Visit a parse tree produced by exprsParser#expressio.
    def visitExpressio(self, ctx):
        [expr] = list(ctx.getChildren())
        self.visit(expr)


    # Visit a parse tree produced by exprsParser#printstack.
    def visitPrintstack(self, ctx):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#pop.
    def visitPop(self, ctx):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#numero.
    def visitNumero(self, ctx):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#operador.
    def visitOperador(self, ctx):
        [OP] = list(ctx.getChildren())
        op = OP.getText()
        
        if (len(stack) < 2):
            print("Error al visitar operador. Falten elements a l'stack!")
        
        dre = self.stack.pop()
        esq = self.stack.pop()
        
        match op:
            case '+':
                self.stack.append(esq + dre)
            case '-':
                self.stack.append(esq - dre)
            case '*':
                self.stack.append(esq * dre)
            case '/':
                self.stack.append(esq / dre)
            case 'mod':
                self.stack.append(esq % dre)


    # Visit a parse tree produced by exprsParser#op.
    def visitOp(self, ctx):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#function.
    def visitFunction(self, ctx):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#blocDeFuncio.
    def visitBlocDeFuncio(self, ctx):
        return self.visitChildren(ctx)



input_stream = InputStream("function hola(a, b) write 3 end write 3 ")#input('? '))
lexer = exprsLexer(input_stream)
token_stream = CommonTokenStream(lexer)
parser = exprsParser(token_stream)
tree = parser.root()
print(tree.toStringTree(recog=parser))

visitor = TreeVisitor()
visitor.visit(tree)