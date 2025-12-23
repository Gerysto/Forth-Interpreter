# Generated from forth.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .forthParser import forthParser
else:
    from forthParser import forthParser

# This class defines a complete generic visitor for a parse tree produced by forthParser.

class forthVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by forthParser#root.
    def visitRoot(self, ctx:forthParser.RootContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#block.
    def visitBlock(self, ctx:forthParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#statement.
    def visitStatement(self, ctx:forthParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#numero.
    def visitNumero(self, ctx:forthParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#operador.
    def visitOperador(self, ctx:forthParser.OperadorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#relacional.
    def visitRelacional(self, ctx:forthParser.RelacionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#boolea.
    def visitBoolea(self, ctx:forthParser.BooleaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#manipulacioStack.
    def visitManipulacioStack(self, ctx:forthParser.ManipulacioStackContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#printStack.
    def visitPrintStack(self, ctx:forthParser.PrintStackContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#pop.
    def visitPop(self, ctx:forthParser.PopContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#cridaFuncio.
    def visitCridaFuncio(self, ctx:forthParser.CridaFuncioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#op.
    def visitOp(self, ctx:forthParser.OpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#rel.
    def visitRel(self, ctx:forthParser.RelContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#bool.
    def visitBool(self, ctx:forthParser.BoolContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#stackOp.
    def visitStackOp(self, ctx:forthParser.StackOpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#function.
    def visitFunction(self, ctx:forthParser.FunctionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#recurse.
    def visitRecurse(self, ctx:forthParser.RecurseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by forthParser#conditional.
    def visitConditional(self, ctx:forthParser.ConditionalContext):
        return self.visitChildren(ctx)



del forthParser