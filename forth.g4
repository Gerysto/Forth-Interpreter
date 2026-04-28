grammar forth ;

root : (function | word)* EOF
     ;

block : statement*
      ;

statement : word
          | conditional
          | recurse
          ;

word  : NUM                             # numero
      | op                              # operador
      | rel                             # relacional
      | bool                            # boolea
      | stackOp                         # manipulacioStack
      | '.s'                            # printStack
      | '.'                             # pop
      | ID                              # cridaFuncio
      ;

op   : '+' | '-' | '*' | '/' | 'mod'
     ;

rel  : '<' | '>' | '<=' | '>=' | '=='| '<>'
     ;

bool : 'not' | 'and' | 'or'
     ;

stackOp : 'swap' | '2swap'
        | 'dup'  | '2dup'
        | 'over' | '2over'
        | 'drop' | '2drop'
        | 'rot'
        ;


function : ':' ID block ';'
         ;

recurse : 'recurse'
        ;

conditional : 'if' block ('else' block)? 'endif'
            ;


NUM : '-'?[0-9]+ ;
ID : [0-9a-zA-Z]+ ;
WS : [ \t\n\r]+ -> skip ;
COMENTARI : '(' .*? ')' -> skip ;

LEXICAL_ERROR : . ;