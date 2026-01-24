"""
Lexer test cases for TyC compiler - 100 test cases covering:
- Keywords and identifiers
- Literals (int, float, string)
- Operators and separators
- Comments and whitespace
- Error cases (unclosed strings, illegal escape, unrecognized chars)
"""

import pytest
from tests.utils import Tokenizer


# ========== KEYWORDS TESTS (10 tests) ==========

def test_keyword_auto():
    """Test 'auto' keyword"""
    tokenizer = Tokenizer("auto")
    result = tokenizer.get_tokens_as_string()
    assert "AUTO" in result

def test_keyword_int():
    """Test 'int' keyword"""
    tokenizer = Tokenizer("int")
    result = tokenizer.get_tokens_as_string()
    assert "INT" in result

def test_keyword_float():
    """Test 'float' keyword"""
    tokenizer = Tokenizer("float x")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT" in result

def test_keyword_string():
    """Test 'string' keyword"""
    tokenizer = Tokenizer("string")
    result = tokenizer.get_tokens_as_string()
    assert "STRING" in result

def test_keyword_void():
    """Test 'void' keyword"""
    tokenizer = Tokenizer("void main")
    result = tokenizer.get_tokens_as_string()
    assert "VOID" in result

def test_keyword_if():
    """Test 'if' keyword"""
    tokenizer = Tokenizer("if (x > 0)")
    result = tokenizer.get_tokens_as_string()
    assert "IF" in result

def test_keyword_else():
    """Test 'else' keyword"""
    tokenizer = Tokenizer("else")
    result = tokenizer.get_tokens_as_string()
    assert "ELSE" in result

def test_keyword_while():
    """Test 'while' keyword"""
    tokenizer = Tokenizer("while (true)")
    result = tokenizer.get_tokens_as_string()
    assert "WHILE" in result

def test_keyword_for():
    """Test 'for' keyword"""
    tokenizer = Tokenizer("for (;;)")
    result = tokenizer.get_tokens_as_string()
    assert "FOR" in result

def test_keyword_struct():
    """Test 'struct' keyword"""
    tokenizer = Tokenizer("struct Point")
    result = tokenizer.get_tokens_as_string()
    assert "STRUCT" in result

# ========== MORE KEYWORDS (8 tests) ==========

def test_keyword_return():
    """Test 'return' keyword"""
    tokenizer = Tokenizer("return 0")
    result = tokenizer.get_tokens_as_string()
    assert "RETURN" in result

def test_keyword_break():
    """Test 'break' keyword"""
    tokenizer = Tokenizer("break;")
    result = tokenizer.get_tokens_as_string()
    assert "BREAK" in result

def test_keyword_continue():
    """Test 'continue' keyword"""
    tokenizer = Tokenizer("continue;")
    result = tokenizer.get_tokens_as_string()
    assert "CONTINUE" in result

def test_keyword_switch():
    """Test 'switch' keyword"""
    tokenizer = Tokenizer("switch (x)")
    result = tokenizer.get_tokens_as_string()
    assert "SWITCH" in result

def test_keyword_case():
    """Test 'case' keyword"""
    tokenizer = Tokenizer("case 1:")
    result = tokenizer.get_tokens_as_string()
    assert "CASE" in result

def test_keyword_default():
    """Test 'default' keyword"""
    tokenizer = Tokenizer("default:")
    result = tokenizer.get_tokens_as_string()
    assert "DEFAULT" in result

def test_all_keywords_together():
    """Test multiple keywords in one source"""
    source = "int auto float string void if else while for struct return break continue switch case default"
    tokenizer = Tokenizer(source)
    result = tokenizer.get_tokens_as_string()
    assert "INT" in result and "AUTO" in result and "WHILE" in result

def test_keyword_case_sensitive():
    """Test that keywords are case-sensitive"""
    tokenizer = Tokenizer("Int INT int")
    result = tokenizer.get_tokens_as_string()
    # INT should be keyword, Int and INT are identifiers or INT keyword
    assert "INT" in result

# ========== IDENTIFIERS TESTS (12 tests) ==========

def test_identifier_simple():
    """Test simple identifier"""
    tokenizer = Tokenizer("x")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "x" in result

def test_identifier_with_underscore():
    """Test identifier with underscore"""
    tokenizer = Tokenizer("_var")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "_var" in result

def test_identifier_with_digits():
    """Test identifier with digits"""
    tokenizer = Tokenizer("var123")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "var123" in result

def test_identifier_long_name():
    """Test long identifier"""
    tokenizer = Tokenizer("myVariableNameWithManyLetters")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

def test_identifier_multiple():
    """Test multiple identifiers"""
    tokenizer = Tokenizer("x y z")
    result = tokenizer.get_tokens_as_string()
    assert result.count("ID") >= 3

def test_identifier_camelcase():
    """Test camelCase identifiers"""
    tokenizer = Tokenizer("myVar myFunc MyClass")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

def test_identifier_snake_case():
    """Test snake_case identifiers"""
    tokenizer = Tokenizer("my_var my_func")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

def test_identifier_with_all_chars():
    """Test identifier with letters, digits, underscores"""
    tokenizer = Tokenizer("_abc123_XYZ")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

def test_identifier_single_letter():
    """Test single letter identifiers"""
    tokenizer = Tokenizer("a b c X Y Z")
    result = tokenizer.get_tokens_as_string()
    assert result.count("ID") >= 6

def test_identifier_single_underscore():
    """Test single underscore as identifier"""
    tokenizer = Tokenizer("_")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

def test_identifier_starting_with_letter():
    """Test identifiers start with letter"""
    tokenizer = Tokenizer("abc XYZ a1b2c3")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

def test_identifier_reserved_not_keyword():
    """Test that reserved names that aren't keywords can be identifiers"""
    tokenizer = Tokenizer("printInt readInt")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result

# ========== INTEGER LITERALS TESTS (10 tests) ==========

def test_integer_zero():
    """Test integer literal zero"""
    tokenizer = Tokenizer("0")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result and "0" in result

def test_integer_single_digit():
    """Test single digit integer"""
    tokenizer = Tokenizer("5")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

def test_integer_multi_digit():
    """Test multi-digit integer"""
    tokenizer = Tokenizer("12345")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result and "12345" in result

def test_integer_large_number():
    """Test large integer"""
    tokenizer = Tokenizer("999999999")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

def test_integer_leading_zero():
    """Test integer with leading zero"""
    tokenizer = Tokenizer("0123")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

def test_integer_multiple():
    """Test multiple integers"""
    tokenizer = Tokenizer("1 2 3")
    result = tokenizer.get_tokens_as_string()
    assert result.count("INT_LIT") >= 3

def test_integer_in_expression():
    """Test integer in expression"""
    tokenizer = Tokenizer("10 + 20")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result and "PLUS" in result

def test_integer_negative_unary():
    """Test negative integer (unary minus)"""
    tokenizer = Tokenizer("-5")
    result = tokenizer.get_tokens_as_string()
    assert "MINUS" in result and "INT_LIT" in result

def test_integer_all_digits():
    """Test all digits 0-9"""
    tokenizer = Tokenizer("0123456789")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

def test_integer_followed_by_identifier():
    """Test integer followed by identifier"""
    tokenizer = Tokenizer("123abc")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result and "ID" in result

# ========== FLOAT LITERALS TESTS (10 tests) ==========

def test_float_decimal():
    """Test float with decimal point"""
    tokenizer = Tokenizer("3.14")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result and "3.14" in result

def test_float_zero_decimal():
    """Test float zero with decimal"""
    tokenizer = Tokenizer("0.0")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result

def test_float_leading_zero():
    """Test float with leading zero after decimal"""
    tokenizer = Tokenizer(".5")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result and ".5" in result

def test_float_trailing_zero():
    """Test float with trailing zero (1.)"""
    tokenizer = Tokenizer("1.")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result and "1." in result

def test_float_scientific():
    """Test float in scientific notation"""
    tokenizer = Tokenizer("1.23e4")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result and "1.23e4" in result

def test_float_scientific_uppercase():
    """Test float scientific with uppercase E"""
    tokenizer = Tokenizer("5.67E-2")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result

def test_float_scientific_positive_exponent():
    """Test float scientific with positive exponent"""
    tokenizer = Tokenizer("2.5E+10")
    result = tokenizer.get_tokens_as_string()
    assert "FLOAT_LIT" in result

def test_float_multiple():
    """Test multiple floats"""
    tokenizer = Tokenizer("1.5 2.7 3.14")
    result = tokenizer.get_tokens_as_string()
    assert result.count("FLOAT_LIT") >= 3

def test_float_negative_unary():
    """Test negative float"""
    tokenizer = Tokenizer("-3.14")
    result = tokenizer.get_tokens_as_string()
    assert "MINUS" in result and "FLOAT_LIT" in result

def test_float_vs_integer():
    """Test distinction between float and integer"""
    tokenizer = Tokenizer("10 10.0")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result and "FLOAT_LIT" in result

# ========== STRING LITERALS TESTS (10 tests) ==========

def test_string_empty():
    """Test empty string"""
    tokenizer = Tokenizer('""')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_simple():
    """Test simple string"""
    tokenizer = Tokenizer('"hello"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result and "hello" in result

def test_string_with_space():
    """Test string with spaces"""
    tokenizer = Tokenizer('"hello world"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_escape_newline():
    """Test string with escaped newline"""
    tokenizer = Tokenizer('"line1\\nline2"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_escape_tab():
    """Test string with escaped tab"""
    tokenizer = Tokenizer('"col1\\tcol2"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_escape_quote():
    """Test string with escaped quote"""
    tokenizer = Tokenizer('"He said \\"hello\\""')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_escape_backslash():
    """Test string with escaped backslash"""
    tokenizer = Tokenizer('"path\\\\to\\\\file"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_escape_sequences():
    """Test string with multiple escape sequences"""
    tokenizer = Tokenizer('"test\\n\\t\\\\end"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

def test_string_multiple():
    """Test multiple strings"""
    tokenizer = Tokenizer('"first" "second" "third"')
    result = tokenizer.get_tokens_as_string()
    assert result.count("STRING_LIT") >= 3

def test_string_with_numbers():
    """Test string containing numbers"""
    tokenizer = Tokenizer('"abc123xyz"')
    result = tokenizer.get_tokens_as_string()
    assert "STRING_LIT" in result

# ========== OPERATORS TESTS (12 tests) ==========

def test_operator_arithmetic():
    """Test arithmetic operators"""
    tokenizer = Tokenizer("+ - * / %")
    result = tokenizer.get_tokens_as_string()
    assert "PLUS" in result and "MINUS" in result and "MUL" in result

def test_operator_comparison():
    """Test comparison operators"""
    tokenizer = Tokenizer("== != < > <= >=")
    result = tokenizer.get_tokens_as_string()
    assert "EQ" in result and "NEQ" in result and "LT" in result

def test_operator_logical():
    """Test logical operators"""
    tokenizer = Tokenizer("&& || !")
    result = tokenizer.get_tokens_as_string()
    assert "AND" in result and "OR" in result and "NOT" in result

def test_operator_increment():
    """Test increment operator"""
    tokenizer = Tokenizer("++")
    result = tokenizer.get_tokens_as_string()
    assert "INC" in result

def test_operator_decrement():
    """Test decrement operator"""
    tokenizer = Tokenizer("--")
    result = tokenizer.get_tokens_as_string()
    assert "DEC" in result

def test_operator_assignment():
    """Test assignment operator"""
    tokenizer = Tokenizer("=")
    result = tokenizer.get_tokens_as_string()
    assert "ASSIGN" in result

def test_operator_member_access():
    """Test member access operator"""
    tokenizer = Tokenizer("p.x")
    result = tokenizer.get_tokens_as_string()
    assert "DOT" in result

def test_operators_in_expression():
    """Test operators in expressions"""
    tokenizer = Tokenizer("x + y * z")
    result = tokenizer.get_tokens_as_string()
    assert "PLUS" in result and "MUL" in result

def test_operators_all():
    """Test all operators together"""
    tokenizer = Tokenizer("+ - * / % == != < > <= >= && || ! ++ -- =")
    result = tokenizer.get_tokens_as_string()
    assert "PLUS" in result and "EQ" in result

def test_operator_modulus():
    """Test modulus operator"""
    tokenizer = Tokenizer("10 % 3")
    result = tokenizer.get_tokens_as_string()
    assert "MOD" in result

def test_operator_precedence():
    """Test operators can be tokenized with precedence"""
    tokenizer = Tokenizer("1 + 2 * 3")
    result = tokenizer.get_tokens_as_string()
    assert "PLUS" in result and "MUL" in result

def test_operator_unary_minus():
    """Test unary minus operator"""
    tokenizer = Tokenizer("-x")
    result = tokenizer.get_tokens_as_string()
    assert "MINUS" in result

# ========== SEPARATORS TESTS (8 tests) ==========

def test_separator_parentheses():
    """Test parentheses"""
    tokenizer = Tokenizer("()")
    result = tokenizer.get_tokens_as_string()
    assert "L_PAREN" in result and "R_PAREN" in result

def test_separator_braces():
    """Test braces"""
    tokenizer = Tokenizer("{}")
    result = tokenizer.get_tokens_as_string()
    assert "L_BRACE" in result and "R_BRACE" in result

def test_separator_brackets():
    """Test brackets"""
    tokenizer = Tokenizer("[]")
    result = tokenizer.get_tokens_as_string()
    assert "L_BRACKET" in result and "R_BRACKET" in result

def test_separator_semicolon():
    """Test semicolon"""
    tokenizer = Tokenizer(";")
    result = tokenizer.get_tokens_as_string()
    assert "SEMI" in result

def test_separator_comma():
    """Test comma"""
    tokenizer = Tokenizer("a, b, c")
    result = tokenizer.get_tokens_as_string()
    assert "COMMA" in result

def test_separator_colon():
    """Test colon"""
    tokenizer = Tokenizer("case 1:")
    result = tokenizer.get_tokens_as_string()
    assert "COLON" in result

def test_separator_all():
    """Test all separators"""
    tokenizer = Tokenizer("(){}[];,:")
    result = tokenizer.get_tokens_as_string()
    assert "L_PAREN" in result and "SEMI" in result and "COLON" in result

def test_separator_in_code():
    """Test separators in actual code"""
    tokenizer = Tokenizer("int main() { return 0; }")
    result = tokenizer.get_tokens_as_string()
    assert "L_PAREN" in result and "L_BRACE" in result

# ========== COMMENTS TESTS (6 tests) ==========

def test_comment_line():
    """Test line comment"""
    tokenizer = Tokenizer("x = 5; // this is a comment")
    result = tokenizer.get_tokens_as_string()
    # Comment should be skipped, so only tokens before it
    assert "INT_LIT" in result and "5" in result

def test_comment_block():
    """Test block comment"""
    tokenizer = Tokenizer("x = 5; /* comment */ y = 10;")
    result = tokenizer.get_tokens_as_string()
    # Block comment should be skipped
    assert "INT_LIT" in result

def test_comment_multiline_block():
    """Test multiline block comment"""
    tokenizer = Tokenizer("/* line 1\nline 2\nline 3 */ x = 5;")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

def test_comment_nested_attempt():
    """Test that nested comments are not allowed but /* */ in comment"""
    tokenizer = Tokenizer("/* outer /* inner */ x = 5;")
    result = tokenizer.get_tokens_as_string()
    # Should handle: outer comment ends at first *, then inner */ and x = 5
    assert "ID" in result

def test_comment_line_with_block_chars():
    """Test line comment can contain block comment syntax"""
    tokenizer = Tokenizer("x = 5; // this has /* and */")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

def test_comment_block_with_line_chars():
    """Test block comment can contain line comment syntax"""
    tokenizer = Tokenizer("/* this has // in it */ x = 5;")
    result = tokenizer.get_tokens_as_string()
    assert "INT_LIT" in result

# ========== WHITESPACE TESTS (4 tests) ==========

def test_whitespace_space():
    """Test spaces are skipped"""
    tokenizer = Tokenizer("x   =   5")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "INT_LIT" in result
    # No WS token should appear

def test_whitespace_tab():
    """Test tabs are skipped"""
    tokenizer = Tokenizer("x\t=\t5")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "INT_LIT" in result

def test_whitespace_newline():
    """Test newlines are skipped"""
    tokenizer = Tokenizer("x\n=\n5")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "INT_LIT" in result

def test_whitespace_mixed():
    """Test mixed whitespace"""
    tokenizer = Tokenizer("x  \t  \n  =  \n\t  5")
    result = tokenizer.get_tokens_as_string()
    assert "ID" in result and "ASSIGN" in result and "INT_LIT" in result

# ========== ERROR CASES TESTS (8 tests) ==========

def test_error_unrecognized_char():
    """Test unrecognized character raises error"""
    tokenizer = Tokenizer("@")
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_multiple_unrecognized():
    """Test multiple unrecognized characters"""
    tokenizer = Tokenizer("x @ y")
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_unclosed_string():
    """Test unclosed string raises error"""
    tokenizer = Tokenizer('"unclosed')
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_unclosed_string_with_content():
    """Test unclosed string with escape sequences"""
    tokenizer = Tokenizer('"hello\\n')
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_illegal_escape():
    """Test illegal escape sequence"""
    tokenizer = Tokenizer('"hello\\xworld"')
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_illegal_escape_variants():
    """Test various illegal escapes"""
    tokenizer = Tokenizer('"\\a"')
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_newline_in_string():
    """Test unescaped newline in string"""
    tokenizer = Tokenizer('"hello\nworld"')
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

def test_error_carriage_return_in_string():
    """Test unescaped carriage return in string"""
    tokenizer = Tokenizer('"hello\rworld"')
    with pytest.raises(Exception):
        tokenizer.get_tokens_as_string()

# ========== COMPLEX TESTS (2 tests) ==========

def test_complex_function_declaration():
    """Test tokenizing function declaration"""
    source = "int add(int x, int y) { return x + y; }"
    tokenizer = Tokenizer(source)
    result = tokenizer.get_tokens_as_string()
    assert "INT" in result and "L_PAREN" in result and "RETURN" in result

def test_complex_struct_declaration():
    """Test tokenizing struct declaration"""
    source = "struct Point { int x; int y; };"
    tokenizer = Tokenizer(source)
    result = tokenizer.get_tokens_as_string()
    assert "STRUCT" in result and "L_BRACE" in result and "SEMI" in result
    