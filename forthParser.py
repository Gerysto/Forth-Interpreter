# Generated from forth.g4 by ANTLR 4.13.2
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
        4,1,32,51,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,1,0,5,0,18,8,0,10,0,12,0,21,9,0,1,0,1,0,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,3,1,32,8,1,1,2,1,2,1,3,1,3,1,4,1,4,1,5,1,5,1,6,1,6,
        1,6,1,6,1,6,1,7,1,7,3,7,49,8,7,1,7,0,0,8,0,2,4,6,8,10,12,14,0,4,
        1,0,3,7,1,0,8,13,1,0,14,16,1,0,17,25,50,0,19,1,0,0,0,2,31,1,0,0,
        0,4,33,1,0,0,0,6,35,1,0,0,0,8,37,1,0,0,0,10,39,1,0,0,0,12,41,1,0,
        0,0,14,48,1,0,0,0,16,18,3,2,1,0,17,16,1,0,0,0,18,21,1,0,0,0,19,17,
        1,0,0,0,19,20,1,0,0,0,20,22,1,0,0,0,21,19,1,0,0,0,22,23,5,0,0,1,
        23,1,1,0,0,0,24,32,5,29,0,0,25,32,3,4,2,0,26,32,3,6,3,0,27,32,3,
        8,4,0,28,32,3,10,5,0,29,32,5,1,0,0,30,32,5,2,0,0,31,24,1,0,0,0,31,
        25,1,0,0,0,31,26,1,0,0,0,31,27,1,0,0,0,31,28,1,0,0,0,31,29,1,0,0,
        0,31,30,1,0,0,0,32,3,1,0,0,0,33,34,7,0,0,0,34,5,1,0,0,0,35,36,7,
        1,0,0,36,7,1,0,0,0,37,38,7,2,0,0,38,9,1,0,0,0,39,40,7,3,0,0,40,11,
        1,0,0,0,41,42,5,26,0,0,42,43,5,30,0,0,43,44,3,14,7,0,44,45,5,27,
        0,0,45,13,1,0,0,0,46,49,3,2,1,0,47,49,5,28,0,0,48,46,1,0,0,0,48,
        47,1,0,0,0,49,15,1,0,0,0,3,19,31,48
    ]

class forthParser ( Parser ):

    grammarFileName = "forth.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'.s'", "'.'", "'+'", "'-'", "'*'", "'/'", 
                     "'mod'", "'<'", "'>'", "'<='", "'>='", "'=='", "'<>'", 
                     "'not'", "'and'", "'or'", "'swap'", "'2swap'", "'dup'", 
                     "'2dup'", "'over'", "'2over'", "'rot'", "'drop'", "'2drop'", 
                     "':'", "';'", "'recurse'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "NUM", "ID", "WS", "LEXICAL_ERROR" ]

    RULE_root = 0
    RULE_word = 1
    RULE_op = 2
    RULE_rel = 3
    RULE_bool = 4
    RULE_stackOp = 5
    RULE_func = 6
    RULE_blocfunc = 7

    ruleNames =  [ "root", "word", "op", "rel", "bool", "stackOp", "func", 
                   "blocfunc" ]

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
    T__25=26
    T__26=27
    T__27=28
    NUM=29
    ID=30
    WS=31
    LEXICAL_ERROR=32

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
            return self.getToken(forthParser.EOF, 0)

        def word(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(forthParser.WordContext)
            else:
                return self.getTypedRuleContext(forthParser.WordContext,i)


        def getRuleIndex(self):
            return forthParser.RULE_root

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRoot" ):
                return visitor.visitRoot(self)
            else:
                return visitor.visitChildren(self)




    def root(self):

        localctx = forthParser.RootContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_root)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 19
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 603979774) != 0):
                self.state = 16
                self.word()
                self.state = 21
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 22
            self.match(forthParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WordContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return forthParser.RULE_word

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class PopContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPop" ):
                return visitor.visitPop(self)
            else:
                return visitor.visitChildren(self)


    class RelacionalContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def rel(self):
            return self.getTypedRuleContext(forthParser.RelContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelacional" ):
                return visitor.visitRelacional(self)
            else:
                return visitor.visitChildren(self)


    class NumeroContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUM(self):
            return self.getToken(forthParser.NUM, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumero" ):
                return visitor.visitNumero(self)
            else:
                return visitor.visitChildren(self)


    class PrintStackContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintStack" ):
                return visitor.visitPrintStack(self)
            else:
                return visitor.visitChildren(self)


    class OperadorContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def op(self):
            return self.getTypedRuleContext(forthParser.OpContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOperador" ):
                return visitor.visitOperador(self)
            else:
                return visitor.visitChildren(self)


    class BooleaContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def bool_(self):
            return self.getTypedRuleContext(forthParser.BoolContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBoolea" ):
                return visitor.visitBoolea(self)
            else:
                return visitor.visitChildren(self)


    class ManipulacioStackContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def stackOp(self):
            return self.getTypedRuleContext(forthParser.StackOpContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitManipulacioStack" ):
                return visitor.visitManipulacioStack(self)
            else:
                return visitor.visitChildren(self)



    def word(self):

        localctx = forthParser.WordContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_word)
        try:
            self.state = 31
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [29]:
                localctx = forthParser.NumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 24
                self.match(forthParser.NUM)
                pass
            elif token in [3, 4, 5, 6, 7]:
                localctx = forthParser.OperadorContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 25
                self.op()
                pass
            elif token in [8, 9, 10, 11, 12, 13]:
                localctx = forthParser.RelacionalContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 26
                self.rel()
                pass
            elif token in [14, 15, 16]:
                localctx = forthParser.BooleaContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 27
                self.bool_()
                pass
            elif token in [17, 18, 19, 20, 21, 22, 23, 24, 25]:
                localctx = forthParser.ManipulacioStackContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 28
                self.stackOp()
                pass
            elif token in [1]:
                localctx = forthParser.PrintStackContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 29
                self.match(forthParser.T__0)
                pass
            elif token in [2]:
                localctx = forthParser.PopContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 30
                self.match(forthParser.T__1)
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
            return forthParser.RULE_op

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOp" ):
                return visitor.visitOp(self)
            else:
                return visitor.visitChildren(self)




    def op(self):

        localctx = forthParser.OpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_op)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 33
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


    class RelContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return forthParser.RULE_rel

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRel" ):
                return visitor.visitRel(self)
            else:
                return visitor.visitChildren(self)




    def rel(self):

        localctx = forthParser.RelContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_rel)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 35
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 16128) != 0)):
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


    class BoolContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return forthParser.RULE_bool

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBool" ):
                return visitor.visitBool(self)
            else:
                return visitor.visitChildren(self)




    def bool_(self):

        localctx = forthParser.BoolContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_bool)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 37
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 114688) != 0)):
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


    class StackOpContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return forthParser.RULE_stackOp

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStackOp" ):
                return visitor.visitStackOp(self)
            else:
                return visitor.visitChildren(self)




    def stackOp(self):

        localctx = forthParser.StackOpContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_stackOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 39
            _la = self._input.LA(1)
            if not((((_la) & ~0x3f) == 0 and ((1 << _la) & 66977792) != 0)):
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
            return forthParser.RULE_func

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class FunctionContext(FuncContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.FuncContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(forthParser.ID, 0)
        def blocfunc(self):
            return self.getTypedRuleContext(forthParser.BlocfuncContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunction" ):
                return visitor.visitFunction(self)
            else:
                return visitor.visitChildren(self)



    def func(self):

        localctx = forthParser.FuncContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_func)
        try:
            localctx = forthParser.FunctionContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 41
            self.match(forthParser.T__25)
            self.state = 42
            self.match(forthParser.ID)
            self.state = 43
            self.blocfunc()
            self.state = 44
            self.match(forthParser.T__26)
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
            return forthParser.RULE_blocfunc

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class BlocDeFuncioContext(BlocfuncContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.BlocfuncContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def word(self):
            return self.getTypedRuleContext(forthParser.WordContext,0)


        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlocDeFuncio" ):
                return visitor.visitBlocDeFuncio(self)
            else:
                return visitor.visitChildren(self)



    def blocfunc(self):

        localctx = forthParser.BlocfuncContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_blocfunc)
        try:
            localctx = forthParser.BlocDeFuncioContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 48
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 29]:
                self.state = 46
                self.word()
                pass
            elif token in [28]:
                self.state = 47
                self.match(forthParser.T__27)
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





