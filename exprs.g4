// Gramàtica senzilla

grammar exprs;

root : (func | bloc)* EOF ;         

bloc : instr+ 
     ;

instr : ID ':=' expr                        # assignacio
      | 'write' expr                        # write
      | 'if' exprel 'then' bloc 'end'       # if
      | 'while' exprel 'do' bloc 'end'      # while
      | 'return' expr                       # return
      | ID'('l_par_call')'                  # call
      ;

expr : <assoc=right> expr '^' expr           # pow
     | expr ('*' | '/') expr                 # muldiv 
     | expr ('+' | '-') expr                 # sumsub
     | NUM                                   # numero
     | ID                                    # id
     ;

exprel : expr ('=<' | '=>' | '>' | '<') expr      # relational
       | expr ('==' | '<>') expr                  # equality
       | ('false' | 'true')                       # truefalse
       ;

l_par : ID (',' ID)*    # lpar
      |                 # argumentsbuit 
      ;

l_par_call : expr (',' expr)*      # lparcall
           |                       # argumentsbuitcall
           ;
func : 'function' ID'(' l_par ')' bloc 'end' # function
     ;

NUM : [0-9]+ ;
ID : [a-zA-Z]+;
WS : [ \t\n\r]+ -> skip ;