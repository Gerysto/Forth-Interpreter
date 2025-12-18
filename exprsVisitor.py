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


    # Visit a parse tree produced by exprsParser#assignacio.
    def visitAssignacio(self, ctx:exprsParser.AssignacioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#write.
    def visitWrite(self, ctx:exprsParser.WriteContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#if.
    def visitIf(self, ctx:exprsParser.IfContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#while.
    def visitWhile(self, ctx:exprsParser.WhileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#return.
    def visitReturn(self, ctx:exprsParser.ReturnContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#call.
    def visitCall(self, ctx:exprsParser.CallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#numero.
    def visitNumero(self, ctx:exprsParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#sumsub.
    def visitSumsub(self, ctx:exprsParser.SumsubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#pow.
    def visitPow(self, ctx:exprsParser.PowContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#id.
    def visitId(self, ctx:exprsParser.IdContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#muldiv.
    def visitMuldiv(self, ctx:exprsParser.MuldivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#relational.
    def visitRelational(self, ctx:exprsParser.RelationalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#equality.
    def visitEquality(self, ctx:exprsParser.EqualityContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#truefalse.
    def visitTruefalse(self, ctx:exprsParser.TruefalseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#lpar.
    def visitLpar(self, ctx:exprsParser.LparContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#argumentsbuit.
    def visitArgumentsbuit(self, ctx:exprsParser.ArgumentsbuitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#lparcall.
    def visitLparcall(self, ctx:exprsParser.LparcallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#argumentsbuitcall.
    def visitArgumentsbuitcall(self, ctx:exprsParser.ArgumentsbuitcallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by exprsParser#function.
    def visitFunction(self, ctx:exprsParser.FunctionContext):
        return self.visitChildren(ctx)



del exprsParser