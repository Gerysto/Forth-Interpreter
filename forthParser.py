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
        4,1,36,76,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,1,0,1,0,5,0,25,8,0,10,0,12,0,
        28,9,0,1,0,1,0,1,1,5,1,33,8,1,10,1,12,1,36,9,1,1,2,1,2,1,2,3,2,41,
        8,2,1,3,1,3,1,3,1,3,1,3,1,3,1,3,1,3,3,3,51,8,3,1,4,1,4,1,5,1,5,1,
        6,1,6,1,7,1,7,1,8,1,8,1,8,1,8,1,8,1,9,1,9,1,10,1,10,1,10,1,10,3,
        10,72,8,10,1,10,1,10,1,10,0,0,11,0,2,4,6,8,10,12,14,16,18,20,0,4,
        1,0,3,7,1,0,8,13,1,0,14,16,1,0,17,25,77,0,26,1,0,0,0,2,34,1,0,0,
        0,4,40,1,0,0,0,6,50,1,0,0,0,8,52,1,0,0,0,10,54,1,0,0,0,12,56,1,0,
        0,0,14,58,1,0,0,0,16,60,1,0,0,0,18,65,1,0,0,0,20,67,1,0,0,0,22,25,
        3,16,8,0,23,25,3,6,3,0,24,22,1,0,0,0,24,23,1,0,0,0,25,28,1,0,0,0,
        26,24,1,0,0,0,26,27,1,0,0,0,27,29,1,0,0,0,28,26,1,0,0,0,29,30,5,
        0,0,1,30,1,1,0,0,0,31,33,3,4,2,0,32,31,1,0,0,0,33,36,1,0,0,0,34,
        32,1,0,0,0,34,35,1,0,0,0,35,3,1,0,0,0,36,34,1,0,0,0,37,41,3,6,3,
        0,38,41,3,20,10,0,39,41,3,18,9,0,40,37,1,0,0,0,40,38,1,0,0,0,40,
        39,1,0,0,0,41,5,1,0,0,0,42,51,5,32,0,0,43,51,3,8,4,0,44,51,3,10,
        5,0,45,51,3,12,6,0,46,51,3,14,7,0,47,51,5,1,0,0,48,51,5,2,0,0,49,
        51,5,33,0,0,50,42,1,0,0,0,50,43,1,0,0,0,50,44,1,0,0,0,50,45,1,0,
        0,0,50,46,1,0,0,0,50,47,1,0,0,0,50,48,1,0,0,0,50,49,1,0,0,0,51,7,
        1,0,0,0,52,53,7,0,0,0,53,9,1,0,0,0,54,55,7,1,0,0,55,11,1,0,0,0,56,
        57,7,2,0,0,57,13,1,0,0,0,58,59,7,3,0,0,59,15,1,0,0,0,60,61,5,26,
        0,0,61,62,5,33,0,0,62,63,3,2,1,0,63,64,5,27,0,0,64,17,1,0,0,0,65,
        66,5,28,0,0,66,19,1,0,0,0,67,68,5,29,0,0,68,71,3,2,1,0,69,70,5,30,
        0,0,70,72,3,2,1,0,71,69,1,0,0,0,71,72,1,0,0,0,72,73,1,0,0,0,73,74,
        5,31,0,0,74,21,1,0,0,0,6,24,26,34,40,50,71
    ]

class forthParser ( Parser ):

    grammarFileName = "forth.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'.s'", "'.'", "'+'", "'-'", "'*'", "'/'", 
                     "'mod'", "'<'", "'>'", "'<='", "'>='", "'=='", "'<>'", 
                     "'not'", "'and'", "'or'", "'swap'", "'2swap'", "'dup'", 
                     "'2dup'", "'over'", "'2over'", "'drop'", "'2drop'", 
                     "'rot'", "':'", "';'", "'recurse'", "'if'", "'else'", 
                     "'endif'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "NUM", "ID", "WS", "COMENTARI", "LEXICAL_ERROR" ]

    RULE_root = 0
    RULE_block = 1
    RULE_statement = 2
    RULE_word = 3
    RULE_op = 4
    RULE_rel = 5
    RULE_bool = 6
    RULE_stackOp = 7
    RULE_function = 8
    RULE_recurse = 9
    RULE_conditional = 10

    ruleNames =  [ "root", "block", "statement", "word", "op", "rel", "bool", 
                   "stackOp", "function", "recurse", "conditional" ]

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
    T__28=29
    T__29=30
    T__30=31
    NUM=32
    ID=33
    WS=34
    COMENTARI=35
    LEXICAL_ERROR=36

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

        def function(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(forthParser.FunctionContext)
            else:
                return self.getTypedRuleContext(forthParser.FunctionContext,i)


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
            self.state = 26
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 13019119614) != 0):
                self.state = 24
                self._errHandler.sync(self)
                token = self._input.LA(1)
                if token in [26]:
                    self.state = 22
                    self.function()
                    pass
                elif token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 32, 33]:
                    self.state = 23
                    self.word()
                    pass
                else:
                    raise NoViableAltException(self)

                self.state = 28
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 29
            self.match(forthParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(forthParser.StatementContext)
            else:
                return self.getTypedRuleContext(forthParser.StatementContext,i)


        def getRuleIndex(self):
            return forthParser.RULE_block

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = forthParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 34
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 13757317118) != 0):
                self.state = 31
                self.statement()
                self.state = 36
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def word(self):
            return self.getTypedRuleContext(forthParser.WordContext,0)


        def conditional(self):
            return self.getTypedRuleContext(forthParser.ConditionalContext,0)


        def recurse(self):
            return self.getTypedRuleContext(forthParser.RecurseContext,0)


        def getRuleIndex(self):
            return forthParser.RULE_statement

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = forthParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_statement)
        try:
            self.state = 40
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 32, 33]:
                self.enterOuterAlt(localctx, 1)
                self.state = 37
                self.word()
                pass
            elif token in [29]:
                self.enterOuterAlt(localctx, 2)
                self.state = 38
                self.conditional()
                pass
            elif token in [28]:
                self.enterOuterAlt(localctx, 3)
                self.state = 39
                self.recurse()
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


    class CridaFuncioContext(WordContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a forthParser.WordContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ID(self):
            return self.getToken(forthParser.ID, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCridaFuncio" ):
                return visitor.visitCridaFuncio(self)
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
        self.enterRule(localctx, 6, self.RULE_word)
        try:
            self.state = 50
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [32]:
                localctx = forthParser.NumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 42
                self.match(forthParser.NUM)
                pass
            elif token in [3, 4, 5, 6, 7]:
                localctx = forthParser.OperadorContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 43
                self.op()
                pass
            elif token in [8, 9, 10, 11, 12, 13]:
                localctx = forthParser.RelacionalContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 44
                self.rel()
                pass
            elif token in [14, 15, 16]:
                localctx = forthParser.BooleaContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 45
                self.bool_()
                pass
            elif token in [17, 18, 19, 20, 21, 22, 23, 24, 25]:
                localctx = forthParser.ManipulacioStackContext(self, localctx)
                self.enterOuterAlt(localctx, 5)
                self.state = 46
                self.stackOp()
                pass
            elif token in [1]:
                localctx = forthParser.PrintStackContext(self, localctx)
                self.enterOuterAlt(localctx, 6)
                self.state = 47
                self.match(forthParser.T__0)
                pass
            elif token in [2]:
                localctx = forthParser.PopContext(self, localctx)
                self.enterOuterAlt(localctx, 7)
                self.state = 48
                self.match(forthParser.T__1)
                pass
            elif token in [33]:
                localctx = forthParser.CridaFuncioContext(self, localctx)
                self.enterOuterAlt(localctx, 8)
                self.state = 49
                self.match(forthParser.ID)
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
        self.enterRule(localctx, 8, self.RULE_op)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 52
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
        self.enterRule(localctx, 10, self.RULE_rel)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 54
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
        self.enterRule(localctx, 12, self.RULE_bool)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 56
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
        self.enterRule(localctx, 14, self.RULE_stackOp)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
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


    class FunctionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(forthParser.ID, 0)

        def block(self):
            return self.getTypedRuleContext(forthParser.BlockContext,0)


        def getRuleIndex(self):
            return forthParser.RULE_function

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunction" ):
                return visitor.visitFunction(self)
            else:
                return visitor.visitChildren(self)




    def function(self):

        localctx = forthParser.FunctionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_function)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 60
            self.match(forthParser.T__25)
            self.state = 61
            self.match(forthParser.ID)
            self.state = 62
            self.block()
            self.state = 63
            self.match(forthParser.T__26)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class RecurseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return forthParser.RULE_recurse

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRecurse" ):
                return visitor.visitRecurse(self)
            else:
                return visitor.visitChildren(self)




    def recurse(self):

        localctx = forthParser.RecurseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_recurse)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 65
            self.match(forthParser.T__27)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ConditionalContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def block(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(forthParser.BlockContext)
            else:
                return self.getTypedRuleContext(forthParser.BlockContext,i)


        def getRuleIndex(self):
            return forthParser.RULE_conditional

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitConditional" ):
                return visitor.visitConditional(self)
            else:
                return visitor.visitChildren(self)




    def conditional(self):

        localctx = forthParser.ConditionalContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_conditional)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 67
            self.match(forthParser.T__28)
            self.state = 68
            self.block()
            self.state = 71
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==30:
                self.state = 69
                self.match(forthParser.T__29)
                self.state = 70
                self.block()


            self.state = 73
            self.match(forthParser.T__30)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





