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
        4,1,28,117,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,1,0,1,0,5,0,19,8,0,10,0,12,0,22,9,0,1,0,1,0,1,1,4,1,27,
        8,1,11,1,12,1,28,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,
        1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,1,2,3,2,55,8,2,1,3,1,
        3,1,3,3,3,60,8,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,5,3,71,8,3,
        10,3,12,3,74,9,3,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,1,4,3,4,85,8,4,
        1,5,1,5,1,5,5,5,90,8,5,10,5,12,5,93,9,5,1,5,3,5,96,8,5,1,6,1,6,1,
        6,5,6,101,8,6,10,6,12,6,104,9,6,1,6,3,6,107,8,6,1,7,1,7,1,7,1,7,
        1,7,1,7,1,7,1,7,1,7,0,1,6,8,0,2,4,6,8,10,12,14,0,5,1,0,12,13,1,0,
        14,15,1,0,16,19,1,0,20,21,1,0,22,23,126,0,20,1,0,0,0,2,26,1,0,0,
        0,4,54,1,0,0,0,6,59,1,0,0,0,8,84,1,0,0,0,10,95,1,0,0,0,12,106,1,
        0,0,0,14,108,1,0,0,0,16,19,3,14,7,0,17,19,3,2,1,0,18,16,1,0,0,0,
        18,17,1,0,0,0,19,22,1,0,0,0,20,18,1,0,0,0,20,21,1,0,0,0,21,23,1,
        0,0,0,22,20,1,0,0,0,23,24,5,0,0,1,24,1,1,0,0,0,25,27,3,4,2,0,26,
        25,1,0,0,0,27,28,1,0,0,0,28,26,1,0,0,0,28,29,1,0,0,0,29,3,1,0,0,
        0,30,31,5,27,0,0,31,32,5,1,0,0,32,55,3,6,3,0,33,34,5,2,0,0,34,55,
        3,6,3,0,35,36,5,3,0,0,36,37,3,8,4,0,37,38,5,4,0,0,38,39,3,2,1,0,
        39,40,5,5,0,0,40,55,1,0,0,0,41,42,5,6,0,0,42,43,3,8,4,0,43,44,5,
        7,0,0,44,45,3,2,1,0,45,46,5,5,0,0,46,55,1,0,0,0,47,48,5,8,0,0,48,
        55,3,6,3,0,49,50,5,27,0,0,50,51,5,9,0,0,51,52,3,12,6,0,52,53,5,10,
        0,0,53,55,1,0,0,0,54,30,1,0,0,0,54,33,1,0,0,0,54,35,1,0,0,0,54,41,
        1,0,0,0,54,47,1,0,0,0,54,49,1,0,0,0,55,5,1,0,0,0,56,57,6,3,-1,0,
        57,60,5,26,0,0,58,60,5,27,0,0,59,56,1,0,0,0,59,58,1,0,0,0,60,72,
        1,0,0,0,61,62,10,5,0,0,62,63,5,11,0,0,63,71,3,6,3,5,64,65,10,4,0,
        0,65,66,7,0,0,0,66,71,3,6,3,5,67,68,10,3,0,0,68,69,7,1,0,0,69,71,
        3,6,3,4,70,61,1,0,0,0,70,64,1,0,0,0,70,67,1,0,0,0,71,74,1,0,0,0,
        72,70,1,0,0,0,72,73,1,0,0,0,73,7,1,0,0,0,74,72,1,0,0,0,75,76,3,6,
        3,0,76,77,7,2,0,0,77,78,3,6,3,0,78,85,1,0,0,0,79,80,3,6,3,0,80,81,
        7,3,0,0,81,82,3,6,3,0,82,85,1,0,0,0,83,85,7,4,0,0,84,75,1,0,0,0,
        84,79,1,0,0,0,84,83,1,0,0,0,85,9,1,0,0,0,86,91,5,27,0,0,87,88,5,
        24,0,0,88,90,5,27,0,0,89,87,1,0,0,0,90,93,1,0,0,0,91,89,1,0,0,0,
        91,92,1,0,0,0,92,96,1,0,0,0,93,91,1,0,0,0,94,96,1,0,0,0,95,86,1,
        0,0,0,95,94,1,0,0,0,96,11,1,0,0,0,97,102,3,6,3,0,98,99,5,24,0,0,
        99,101,3,6,3,0,100,98,1,0,0,0,101,104,1,0,0,0,102,100,1,0,0,0,102,
        103,1,0,0,0,103,107,1,0,0,0,104,102,1,0,0,0,105,107,1,0,0,0,106,
        97,1,0,0,0,106,105,1,0,0,0,107,13,1,0,0,0,108,109,5,25,0,0,109,110,
        5,27,0,0,110,111,5,9,0,0,111,112,3,10,5,0,112,113,5,10,0,0,113,114,
        3,2,1,0,114,115,5,5,0,0,115,15,1,0,0,0,12,18,20,28,54,59,70,72,84,
        91,95,102,106
    ]

class exprsParser ( Parser ):

    grammarFileName = "exprs.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "':='", "'write'", "'if'", "'then'", "'end'", 
                     "'while'", "'do'", "'return'", "'('", "')'", "'^'", 
                     "'*'", "'/'", "'+'", "'-'", "'=<'", "'=>'", "'>'", 
                     "'<'", "'=='", "'<>'", "'false'", "'true'", "','", 
                     "'function'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "NUM", "ID", "WS" ]

    RULE_root = 0
    RULE_bloc = 1
    RULE_instr = 2
    RULE_expr = 3
    RULE_exprel = 4
    RULE_l_par = 5
    RULE_l_par_call = 6
    RULE_func = 7

    ruleNames =  [ "root", "bloc", "instr", "expr", "exprel", "l_par", "l_par_call", 
                   "func" ]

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
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    NUM=26
    ID=27
    WS=28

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

        def func(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.FuncContext)
            else:
                return self.getTypedRuleContext(exprsParser.FuncContext,i)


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
            self.state = 20
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 167772492) != 0):
                self.state = 18
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [25]:
                    self.state = 16
                    self.func()
                    pass
                elif token in [2, 3, 6, 8, 27]:
                    self.state = 17
                    self.bloc()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 22
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 23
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
            self.state = 26 
            self._errHandler.sync(self)
            _alt = 1
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt == 1:
                    self.state = 25
                    self.instr()

                else:
                    raise NoViableAltException(self)
                self.state = 28 
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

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



    class CallContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(exprsParser.ID, 0)
        def l_par_call(self):
            return self.getTypedRuleContext(exprsParser.L_par_callContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCall" ):
                return visitor.visitCall(self)
            else:
                return visitor.visitChildren(self)


    class AssignacioContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(exprsParser.ID, 0)
        def expr(self):
            return self.getTypedRuleContext(exprsParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignacio" ):
                return visitor.visitAssignacio(self)
            else:
                return visitor.visitChildren(self)


    class WhileContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def exprel(self):
            return self.getTypedRuleContext(exprsParser.ExprelContext,0)

        def bloc(self):
            return self.getTypedRuleContext(exprsParser.BlocContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhile" ):
                return visitor.visitWhile(self)
            else:
                return visitor.visitChildren(self)


    class WriteContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(exprsParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWrite" ):
                return visitor.visitWrite(self)
            else:
                return visitor.visitChildren(self)


    class IfContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def exprel(self):
            return self.getTypedRuleContext(exprsParser.ExprelContext,0)

        def bloc(self):
            return self.getTypedRuleContext(exprsParser.BlocContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIf" ):
                return visitor.visitIf(self)
            else:
                return visitor.visitChildren(self)


    class ReturnContext(InstrContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.InstrContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self):
            return self.getTypedRuleContext(exprsParser.ExprContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturn" ):
                return visitor.visitReturn(self)
            else:
                return visitor.visitChildren(self)



    def instr(self):

        localctx = exprsParser.InstrContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_instr)
        try:
            self.state = 54
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                localctx = exprsParser.AssignacioContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 30
                self.match(exprsParser.ID)
                self.state = 31
                self.match(exprsParser.T__0)
                self.state = 32
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = exprsParser.WriteContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 33
                self.match(exprsParser.T__1)
                self.state = 34
                self.expr(0)
                pass

            elif la_ == 3:
                localctx = exprsParser.IfContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 35
                self.match(exprsParser.T__2)
                self.state = 36
                self.exprel()
                self.state = 37
                self.match(exprsParser.T__3)
                self.state = 38
                self.bloc()
                self.state = 39
                self.match(exprsParser.T__4)
                pass

            elif la_ == 4:
                localctx = exprsParser.WhileContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 41
                self.match(exprsParser.T__5)
                self.state = 42
                self.exprel()
                self.state = 43
                self.match(exprsParser.T__6)
                self.state = 44
                self.bloc()
                self.state = 45
                self.match(exprsParser.T__4)
                pass

            elif la_ == 5:
                localctx = exprsParser.ReturnContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 47
                self.match(exprsParser.T__7)
                self.state = 48
                self.expr(0)
                pass

            elif la_ == 6:
                localctx = exprsParser.CallContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 49
                self.match(exprsParser.ID)
                self.state = 50
                self.match(exprsParser.T__8)
                self.state = 51
                self.l_par_call()
                self.state = 52
                self.match(exprsParser.T__9)
                pass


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


    class SumsubContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.ExprContext)
            else:
                return self.getTypedRuleContext(exprsParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSumsub" ):
                return visitor.visitSumsub(self)
            else:
                return visitor.visitChildren(self)


    class PowContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.ExprContext)
            else:
                return self.getTypedRuleContext(exprsParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPow" ):
                return visitor.visitPow(self)
            else:
                return visitor.visitChildren(self)


    class IdContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(exprsParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitId" ):
                return visitor.visitId(self)
            else:
                return visitor.visitChildren(self)


    class MuldivContext(ExprContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.ExprContext)
            else:
                return self.getTypedRuleContext(exprsParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMuldiv" ):
                return visitor.visitMuldiv(self)
            else:
                return visitor.visitChildren(self)



    def expr(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = exprsParser.ExprContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 6
        self.enterRecursionRule(localctx, 6, self.RULE_expr, _p)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 59
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [26]:
                localctx = exprsParser.NumeroContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 57
                self.match(exprsParser.NUM)
                pass
            elif token in [27]:
                localctx = exprsParser.IdContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 58
                self.match(exprsParser.ID)
                pass
            else:
                raise NoViableAltException(self)

            self._ctx.stop = self._input.LT(-1)
            self.state = 72
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,6,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 70
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
                    if la_ == 1:
                        localctx = exprsParser.PowContext(self, exprsParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 61
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 62
                        self.match(exprsParser.T__10)
                        self.state = 63
                        self.expr(5)
                        pass

                    elif la_ == 2:
                        localctx = exprsParser.MuldivContext(self, exprsParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 64
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 65
                        _la = self._input.LA(1)
                        if not(_la==12 or _la==13):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 66
                        self.expr(5)
                        pass

                    elif la_ == 3:
                        localctx = exprsParser.SumsubContext(self, exprsParser.ExprContext(self, _parentctx, _parentState))
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expr)
                        self.state = 67
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 68
                        _la = self._input.LA(1)
                        if not(_la==14 or _la==15):
                            self._errHandler.recoverInline(self)
                        else:
                            self._errHandler.reportMatch(self)
                            self.consume()
                        self.state = 69
                        self.expr(4)
                        pass

             
                self.state = 74
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,6,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class ExprelContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_exprel

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class TruefalseContext(ExprelContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprelContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTruefalse" ):
                return visitor.visitTruefalse(self)
            else:
                return visitor.visitChildren(self)


    class RelationalContext(ExprelContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprelContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.ExprContext)
            else:
                return self.getTypedRuleContext(exprsParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelational" ):
                return visitor.visitRelational(self)
            else:
                return visitor.visitChildren(self)


    class EqualityContext(ExprelContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.ExprelContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.ExprContext)
            else:
                return self.getTypedRuleContext(exprsParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEquality" ):
                return visitor.visitEquality(self)
            else:
                return visitor.visitChildren(self)



    def exprel(self):

        localctx = exprsParser.ExprelContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_exprel)
        self._la = 0 # Token type
        try:
            self.state = 84
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,7,self._ctx)
            if la_ == 1:
                localctx = exprsParser.RelationalContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 75
                self.expr(0)
                self.state = 76
                _la = self._input.LA(1)
                if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 983040) != 0)):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 77
                self.expr(0)
                pass

            elif la_ == 2:
                localctx = exprsParser.EqualityContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 79
                self.expr(0)
                self.state = 80
                _la = self._input.LA(1)
                if not(_la==20 or _la==21):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 81
                self.expr(0)
                pass

            elif la_ == 3:
                localctx = exprsParser.TruefalseContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 83
                _la = self._input.LA(1)
                if not(_la==22 or _la==23):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class L_parContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_l_par

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class ArgumentsbuitContext(L_parContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.L_parContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumentsbuit" ):
                return visitor.visitArgumentsbuit(self)
            else:
                return visitor.visitChildren(self)


    class LparContext(L_parContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.L_parContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(exprsParser.ID)
            else:
                return self.getToken(exprsParser.ID, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLpar" ):
                return visitor.visitLpar(self)
            else:
                return visitor.visitChildren(self)



    def l_par(self):

        localctx = exprsParser.L_parContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_l_par)
        self._la = 0 # Token type
        try:
            self.state = 95
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [27]:
                localctx = exprsParser.LparContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 86
                self.match(exprsParser.ID)
                self.state = 91
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==24:
                    self.state = 87
                    self.match(exprsParser.T__23)
                    self.state = 88
                    self.match(exprsParser.ID)
                    self.state = 93
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            elif token in [10]:
                localctx = exprsParser.ArgumentsbuitContext(self, localctx)
                self.enterOuterAlt(localctx, 2)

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


    class L_par_callContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return exprsParser.RULE_l_par_call

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class LparcallContext(L_par_callContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.L_par_callContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(exprsParser.ExprContext)
            else:
                return self.getTypedRuleContext(exprsParser.ExprContext,i)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLparcall" ):
                return visitor.visitLparcall(self)
            else:
                return visitor.visitChildren(self)


    class ArgumentsbuitcallContext(L_par_callContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a exprsParser.L_par_callContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumentsbuitcall" ):
                return visitor.visitArgumentsbuitcall(self)
            else:
                return visitor.visitChildren(self)



    def l_par_call(self):

        localctx = exprsParser.L_par_callContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_l_par_call)
        self._la = 0 # Token type
        try:
            self.state = 106
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [26, 27]:
                localctx = exprsParser.LparcallContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 97
                self.expr(0)
                self.state = 102
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==24:
                    self.state = 98
                    self.match(exprsParser.T__23)
                    self.state = 99
                    self.expr(0)
                    self.state = 104
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass
            elif token in [10]:
                localctx = exprsParser.ArgumentsbuitcallContext(self, localctx)
                self.enterOuterAlt(localctx, 2)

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
        def l_par(self):
            return self.getTypedRuleContext(exprsParser.L_parContext,0)

        def bloc(self):
            return self.getTypedRuleContext(exprsParser.BlocContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunction" ):
                return visitor.visitFunction(self)
            else:
                return visitor.visitChildren(self)



    def func(self):

        localctx = exprsParser.FuncContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_func)
        try:
            localctx = exprsParser.FunctionContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 108
            self.match(exprsParser.T__24)
            self.state = 109
            self.match(exprsParser.ID)
            self.state = 110
            self.match(exprsParser.T__8)
            self.state = 111
            self.l_par()
            self.state = 112
            self.match(exprsParser.T__9)
            self.state = 113
            self.bloc()
            self.state = 114
            self.match(exprsParser.T__4)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[3] = self.expr_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expr_sempred(self, localctx:ExprContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 3)
         




