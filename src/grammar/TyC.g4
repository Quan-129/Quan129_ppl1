grammar TyC;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:
        result = super().emit()
        # SỬA: Thêm [1:] để cắt bỏ dấu ngoặc kép đầu tiên
        raise UncloseString(result.text[1:]) 
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit()
        # SỬA: Thêm [1:] để cắt bỏ dấu ngoặc kép đầu tiên
        raise IllegalEscape(result.text[1:])
    elif tk == self.ERROR_CHAR:
        result = super().emit()
        raise ErrorToken(result.text)
    else:
        return super().emit()
}

options{
	language=Python3;
}

// ========== PARSER RULES ==========
// Program: Sequence of struct and function declarations
program: (structDecl | funcDecl)* EOF;

// Struct declaration: struct Name { members };
structDecl: STRUCT ID L_BRACE structMember* R_BRACE SEMI;
structMember: typeSpec ID SEMI;

// Function declaration: [returnType] name(params) { body }
funcDecl: typeSpec? ID L_PAREN paramList? R_PAREN L_BRACE stmtList R_BRACE;

// Parameter list for function
paramList: typeSpec ID (COMMA typeSpec ID)*;

// Type: primitive (int/float/string) or struct name
typeSpec: INT | FLOAT | STRING | VOID | ID;

// Statements
stmtList: stmt*;

stmt: blockStmt
    | varDecl
    | assignment
    | ifStmt
    | whileStmt
    | forStmt
    | switchStmt
    | returnStmt
    | breakStmt
    | continueStmt
    | exprStmt
    ;

// Variable declaration: [auto|type] name [= expr];
varDecl: AUTO ID (ASSIGN expr)? SEMI
       | typeSpec ID (ASSIGN expr)? SEMI
       ;

// Assignment: id = expr;
assignment: ID ASSIGN expr SEMI
          | ID DOT ID ASSIGN expr SEMI
          ;

// If statement: if (cond) stmt [else stmt]
ifStmt: IF L_PAREN expr R_PAREN stmt (ELSE stmt)?;

// While loop: while (cond) stmt
whileStmt: WHILE L_PAREN expr R_PAREN stmt;

// For loop: for (init; cond; incr) stmt
// For loop: allow declarations or expressions in init (without trailing semicolon)
forStmt: FOR L_PAREN forInit SEMI expr? SEMI forIncr R_PAREN stmt;

// forInit can be empty, a declaration (auto or typed) without trailing semicolon,
// or an assignment/expression (no trailing semicolon).
forInit: /* empty */
    | AUTO ID (ASSIGN expr)?
    | typeSpec ID (ASSIGN expr)?
    | assignmentNoSemi
    | expr
    ;

forIncr: expr?;

// Assignment without trailing semicolon (used inside for init)
assignmentNoSemi: ID ASSIGN expr
         | ID DOT ID ASSIGN expr
         ;

// Switch statement
switchStmt: SWITCH L_PAREN expr R_PAREN L_BRACE switchBody R_BRACE;
switchBody: caseClause* defaultClause?;
caseClause: CASE INT_LIT COLON stmtList;
defaultClause: DEFAULT COLON stmtList;

// Return statement
returnStmt: RETURN expr? SEMI;

// Break statement
breakStmt: BREAK SEMI;

// Continue statement
continueStmt: CONTINUE SEMI;

// Block statement: { stmts }
blockStmt: L_BRACE stmtList R_BRACE;

// Expression statement: expr;
exprStmt: expr SEMI;

// ========== EXPRESSIONS ==========
// Expression with operator precedence

// Lowest precedence: assignment (right-associative)
expr: logicalOr (ASSIGN expr)?;

// Logical OR
logicalOr: logicalAnd (OR logicalAnd)*;

// Logical AND
logicalAnd: equality (AND equality)*;

// Equality
equality: relational ((EQ | NEQ) relational)*;

// Relational
relational: additive ((LT | GT | LE | GE) additive)*;

// Additive
additive: multiplicative ((PLUS | MINUS) multiplicative)*;

// Multiplicative
multiplicative: unary ((MUL | DIV | MOD) unary)*;

// Unary (prefix)
unary: (INC | DEC | NOT | MINUS | PLUS)* postfix;

// Postfix (increment/decrement)
postfix: primary (INC | DEC)*
       | primary DOT ID (INC | DEC)*
       ;

// Primary expressions
primary: FLOAT_LIT
       | INT_LIT
       | STRING_LIT
       | ID
       | ID L_PAREN argList? R_PAREN   // Function call
       | ID DOT ID                     // Struct member access
       | ID L_BRACE initList? R_BRACE  // Struct initialization (Có tên: Point{...})
       | L_PAREN expr R_PAREN          // Parenthesized
       // SỬA: Thêm dòng này để hỗ trợ {30, 40}
       | L_BRACE initList? R_BRACE     
       ;

// Arguments for function call
argList: expr (COMMA expr)*;

// Initialization for struct literal
initList: expr (COMMA expr)*;

// ========== LEXER RULES ==========

// Keywords
AUTO: 'auto';
BREAK: 'break';
CASE: 'case';
CONTINUE: 'continue';
DEFAULT: 'default';
ELSE: 'else';
FLOAT: 'float';
FOR: 'for';
IF: 'if';
INT: 'int';
RETURN: 'return';
STRING: 'string';
STRUCT: 'struct';
SWITCH: 'switch';
VOID: 'void';
WHILE: 'while';

// Identifiers: [a-zA-Z_][a-zA-Z0-9_]*
ID: [a-zA-Z_][a-zA-Z0-9_]*;

// Floating point literals
FLOAT_LIT: [0-9]+ '.' [0-9]* ([eE] [+-]? [0-9]+)?
         | [0-9]* '.' [0-9]+ ([eE] [+-]? [0-9]+)?
         | [0-9]+ [eE] [+-]? [0-9]+
         ;

// Integer literals
INT_LIT: [0-9]+;

// String literals with escape sequences
STRING_LIT: '"' (~["\n\r\\] | '\\' [btnfr"\\])* '"' { self.text = self.text[1:-1]; };

// Unclosed strings
UNCLOSE_STRING: '"' (~["\n\r\\] | '\\' [btnfr"\\])* ('\n' | '\r' | EOF);

// Illegal escape sequences
ILLEGAL_ESCAPE: '"' (~["\n\r\\] | '\\' [btnfr"\\])* '\\' (~[btnfr"\\]);

// Operators
PLUS: '+';
MINUS: '-';
MUL: '*';
DIV: '/';
MOD: '%';
ASSIGN: '=';
EQ: '==';
NEQ: '!=';
LT: '<';
GT: '>';
LE: '<=';
GE: '>=';
AND: '&&';
OR: '||';
NOT: '!';
INC: '++';
DEC: '--';
DOT: '.';

// Separators
L_PAREN: '(';
R_PAREN: ')';
L_BRACE: '{';
R_BRACE: '}';
L_BRACKET: '[';
R_BRACKET: ']';
SEMI: ';';
COMMA: ',';
COLON: ':';

// Whitespace (skip)
WS: [ \t\r\n]+ -> skip;

// Block comment
BLOCK_COMMENT: '/*' .*? '*/' -> skip;

// Line comment
LINE_COMMENT: '//' ~[\r\n]* -> skip;

// Unrecognized character
ERROR_CHAR: .;
