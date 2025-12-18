// Gramàtica senzilla

grammar exprs;

root : (bloc)* EOF ;         

bloc : instr+ 
     ;

instr : expr                           # expressio
      | '.s'                           # printstack
      | '.'                            # pop
      ;

expr : NUM                              # numero
     | op                               # operador
     ;

op   : '+'
     | '-'
     | '*'
     | '/'
     | 'mod'
     ;

func : ':' ID blocfunc ';'              # function
     ;

blocfunc : (expr | 'recurse')           # blocfunc
         ;

NUM : [0-9]+ ;
ID : [a-zA-Z]+;
WS : [ \t\n\r]+ -> skip ;