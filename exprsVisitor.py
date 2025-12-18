# Generated from exprs.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .exprsParser import exprsParser
else:
    from exprsParser import exprsParser

# This class defines a complete generic visitor for a parse tree produced by exprsParser.

class exprsVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by exprsParser#root.
    def visitRoot(self, ctx:exprsParser.RootContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#bloc.
    def visitBloc(self, ctx:exprsParser.BlocContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#expressio.
    def visitExpressio(self, ctx:exprsParser.ExpressioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#printstack.
    def visitPrintstack(self, ctx:exprsParser.PrintstackContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#pop.
    def visitPop(self, ctx:exprsParser.PopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#numero.
    def visitNumero(self, ctx:exprsParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#operador.
    def visitOperador(self, ctx:exprsParser.OperadorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#op.
    def visitOp(self, ctx:exprsParser.OpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#function.
    def visitFunction(self, ctx:exprsParser.FunctionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#blocDeFuncio.
    def visitBlocDeFuncio(self, ctx:exprsParser.BlocDeFuncioContext):
        return self.visitChildren(ctx)



del exprsParser