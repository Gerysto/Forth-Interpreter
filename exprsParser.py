# Generated from exprs.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,13,48,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,1,0,5,0,16,8,0,10,0,12,0,19,9,0,1,0,1,0,1,1,4,1,24,8,1,11,1,12,
        1,25,1,2,1,2,1,2,3,2,31,8,2,1,3,1,3,3,3,35,8,3,1,4,1,4,1,5,1,5,1,
        5,1,5,1,5,1,6,1,6,3,6,46,8,6,1,6,0,0,7,0,2,4,6,8,10,12,0,1,1,0,3,
        7,46,0,17,1,0,0,0,2,23,1,0,0,0,4,30,1,0,0,0,6,34,1,0,0,0,8,36,1,
        0,0,0,10,38,1,0,0,0,12,45,1,0,0,0,14,16,3,2,1,0,15,14,1,0,0,0,16,
        19,1,0,0,0,17,15,1,0,0,0,17,18,1,0,0,0,18,20,1,0,0,0,19,17,1,0,0,
        0,20,21,5,0,0,1,21,1,1,0,0,0,22,24,3,4,2,0,23,22,1,0,0,0,24,25,1,
        0,0,0,25,23,1,0,0,0,25,26,1,0,0,0,26,3,1,0,0,0,27,31,3,6,3,0,28,
        31,5,1,0,0,29,31,5,2,0,0,30,27,1,0,0,0,30,28,1,0,0,0,30,29,1,0,0,
        0,31,5,1,0,0,0,32,35,5,11,0,0,33,35,3,8,4,0,34,32,1,0,0,0,34,33,
        1,0,0,0,35,7,1,0,0,0,36,37,7,0,0,0,37,9,1,0,0,0,38,39,5,8,0,0,39,
        40,5,12,0,0,40,41,3,12,6,0,41,42,5,9,0,0,42,11,1,0,0,0,43,46,3,6,
        3,0,44,46,5,10,0,0,45,43,1,0,0,0,45,44,1,0,0,0,46,13,1,0,0,0,5,17,
        25,30,34,45
    ]

class exprsParser ( Parser ):

    grammarFileName = "exprs.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'.s'", "'.'", "'+'", "'-'", "'*'", "'/'", 
                     "'mod'", "':'", "';'", "'recurse'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "NUM", "ID", 
                      "WS" ]

    RULE_root = 0
    RULE_bloc = 1
    RULE_instr = 2
    RULE_expr = 3
    RULE_op = 4
    RULE_func = 5
    RULE_blocfunc = 6

    ruleNames =  [ "root", "bloc", "instr", "expr", "op", "func", "blocfunc" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    NUM=11
    ID=12
    WS=13

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class RootContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(exprsParser.EOF, 0)

        def bloc(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.BlocContext)
            else:
                return self.getTypedRuleContext(exprsParser.BlocContext,i)


        def getRuleIndex(self):
            return exprsParser.RULE_root

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRoot" ):
                return visitor.visitRoot(self)
            else:
                return visitor.visitChildren(self)




    def root(self):

        localctx = exprsParser.RootContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_root)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 17
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 2302) != 0):
                self.state = 14
                self.bloc()
                self.state = 19
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 20
            self.match(exprsParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlocContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def instr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.InstrContext)
            else:
                return self.getTypedRuleContext(exprsParser.InstrContext,i)


        def getRuleIndex(self):
            return exprsParser.RULE_bloc

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBloc" ):
                return visitor.visitBloc(self)
            else:
                return visitor.visitChildren(self)




    def bloc(self):

        localctx = exprsParser.BlocContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_bloc)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 23 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 22
                    self.instr()

                else:
                    raise NoViableAltException(self)
                self.state = 25 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,1,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class InstrContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_instr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class PopContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPop" ):
                return visitor.visitPop(self)
            else:
                return visitor.visitChildren(self)


    class ExpressioContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(exprsParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpressio" ):
                return visitor.visitExpressio(self)
            else:
                return visitor.visitChildren(self)


    class PrintstackContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintstack" ):
                return visitor.visitPrintstack(self)
            else:
                return visitor.visitChildren(self)



    def instr(self):

        localctx = exprsParser.InstrContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_instr)
        try:
            self.state = 30
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3, 4, 5, 6, 7, 11]:
                localctx = exprsParser.ExpressioContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 27
                self.expr()
                pass
            elif token in [1]:
                localctx = exprsParser.PrintstackContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 28
                self.match(exprsParser.T__0)
                pass
            elif token in [2]:
                localctx = exprsParser.PopContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 29
                self.match(exprsParser.T__1)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_expr

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumeroContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUM(self):
            return self.getToken(exprsParser.NUM, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumero" ):
                return visitor.visitNumero(self)
            else:
                return visitor.visitChildren(self)


    class OperadorContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def op(self):
            return self.getTypedRuleContext(exprsParser.OpContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperador" ):
                return visitor.visitOperador(self)
            else:
                return visitor.visitChildren(self)



    def expr(self):

        localctx = exprsParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_expr)
        try:
            self.state = 34
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [11]:
                localctx = exprsParser.NumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 32
                self.match(exprsParser.NUM)
                pass
            elif token in [3, 4, 5, 6, 7]:
                localctx = exprsParser.OperadorContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 33
                self.op()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class OpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_op

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOp" ):
                return visitor.visitOp(self)
            else:
                return visitor.visitChildren(self)




    def op(self):

        localctx = exprsParser.OpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_op)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 36
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 248) != 0)):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_func

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class FunctionContext(FuncContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.FuncContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(exprsParser.ID, 0)
        def blocfunc(self):
            return self.getTypedRuleContext(exprsParser.BlocfuncContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunction" ):
                return visitor.visitFunction(self)
            else:
                return visitor.visitChildren(self)



    def func(self):

        localctx = exprsParser.FuncContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_func)
        try:
            localctx = exprsParser.FunctionContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 38
            self.match(exprsParser.T__7)
            self.state = 39
            self.match(exprsParser.ID)
            self.state = 40
            self.blocfunc()
            self.state = 41
            self.match(exprsParser.T__8)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlocfuncContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_blocfunc

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class BlocDeFuncioContext(BlocfuncContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.BlocfuncContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(exprsParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlocDeFuncio" ):
                return visitor.visitBlocDeFuncio(self)
            else:
                return visitor.visitChildren(self)



    def blocfunc(self):

        localctx = exprsParser.BlocfuncContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_blocfunc)
        try:
            localctx = exprsParser.BlocDeFuncioContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 45
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [3, 4, 5, 6, 7, 11]:
                self.state = 43
                self.expr()
                pass
            elif token in [10]:
                self.state = 44
                self.match(exprsParser.T__9)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





