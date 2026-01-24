"""
Parser test cases for TyC compiler - 100 test cases covering:
- Program structure (empty, functions, structs)
- Function declarations (with/without return type, parameters)
- Variable declarations (with auto, explicit type, initialization)
- Statements (if, while, for, switch, return, break, continue)
- Expressions (arithmetic, logical, relational, comparisons)
- Struct declarations and member access
- Error cases and syntax validation
"""

import pytest
from tests.utils import Parser


# ========== PROGRAM STRUCTURE TESTS (8 tests) ==========

def test_program_empty():
    """Test empty program"""
    source = ""
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_single_function():
    """Test program with single function"""
    source = "void main() { }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_multiple_functions():
    """Test program with multiple functions"""
    source = """
    int add(int x, int y) { return x + y; }
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_struct_and_function():
    """Test program with struct and function"""
    source = """
    struct Point { int x; int y; };
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_multiple_structs():
    """Test program with multiple structs"""
    source = """
    struct Point { int x; int y; };
    struct Person { string name; int age; };
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_struct_before_function():
    """Test struct declared before function using it"""
    source = """
    struct Point { int x; int y; };
    void printPoint(Point p) { }
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_mixed_declarations():
    """Test mixed struct and function declarations"""
    source = """
    struct A { int x; };
    int foo() { return 1; }
    struct B { float y; };
    float bar() { return 2.5; }
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_program_no_main():
    """Test program without main (should still parse)"""
    source = """
    int add(int x, int y) { return x + y; }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== STRUCT DECLARATION TESTS (10 tests) ==========

def test_struct_empty():
    """Test empty struct"""
    source = "struct Empty { };"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_single_member():
    """Test struct with single member"""
    source = "struct Point { int x; };"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_multiple_members():
    """Test struct with multiple members"""
    source = """
    struct Point { 
        int x; 
        int y; 
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_mixed_types():
    """Test struct with mixed member types"""
    source = """
    struct Person { 
        string name; 
        int age; 
        float height; 
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_with_struct_member():
    """Test struct with another struct as member"""
    source = """
    struct Point { int x; int y; };
    struct Circle { Point center; float radius; };
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_multiple_string_members():
    """Test struct with string members"""
    source = """
    struct Address {
        string street;
        string city;
        string country;
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_multiple_float_members():
    """Test struct with float members"""
    source = """
    struct Vector {
        float x;
        float y;
        float z;
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_large_member_count():
    """Test struct with many members"""
    source = """
    struct Data {
        int a; int b; int c; int d; int e;
        float f; float g; float h;
        string s1; string s2;
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_long_names():
    """Test struct with long member names"""
    source = """
    struct LongStruct {
        int veryLongMemberName;
        float anotherVeryLongMemberName;
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_simple_types_all():
    """Test struct using all primitive types"""
    source = """
    struct AllTypes {
        int intValue;
        float floatValue;
        string stringValue;
    };
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== FUNCTION DECLARATION TESTS (12 tests) ==========

def test_function_void_main():
    """Test void main function"""
    source = "void main() { }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_with_return_type():
    """Test function with explicit return type"""
    source = "int foo() { return 0; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_return_type_inferred():
    """Test function with inferred return type"""
    source = "foo() { return 5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_with_parameters():
    """Test function with parameters"""
    source = "int add(int x, int y) { return x + y; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_single_parameter():
    """Test function with single parameter"""
    source = "void printInt(int value) { }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_multiple_parameters():
    """Test function with multiple parameters"""
    source = """
    void func(int a, float b, string c, int d) { }
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_return_int():
    """Test function returning int"""
    source = "int getValue() { return 42; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_return_float():
    """Test function returning float"""
    source = "float getPi() { return 3.14; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_return_string():
    """Test function returning string"""
    source = 'string getName() { return "John"; }'
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_return_void():
    """Test function returning void"""
    source = "void doSomething() { }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_struct_parameter():
    """Test function with struct parameter"""
    source = """
    struct Point { int x; int y; };
    void printPoint(Point p) { }
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_struct_return():
    """Test function returning struct type"""
    source = """
    struct Point { int x; int y; };
    Point getOrigin() { Point p; return p; }
    void main() { }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== VARIABLE DECLARATION TESTS (12 tests) ==========

def test_var_auto_with_init_int():
    """Test auto variable with int initialization"""
    source = "void main() { auto x = 5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_auto_with_init_float():
    """Test auto variable with float initialization"""
    source = "void main() { auto x = 3.14; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_auto_with_init_string():
    """Test auto variable with string initialization"""
    source = 'void main() { auto x = "hello"; }'
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_auto_without_init():
    """Test auto variable without initialization"""
    source = "void main() { auto x; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_explicit_int():
    """Test explicit int variable"""
    source = "void main() { int x = 10; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_explicit_float():
    """Test explicit float variable"""
    source = "void main() { float x = 2.5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_explicit_string():
    """Test explicit string variable"""
    source = 'void main() { string x = "test"; }'
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_explicit_without_init():
    """Test explicit variable without initialization"""
    source = "void main() { int x; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_multiple_declarations():
    """Test multiple variable declarations"""
    source = """
    void main() {
        int x = 5;
        float y = 3.14;
        string z = "hello";
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_struct_type():
    """Test variable of struct type"""
    source = """
    struct Point { int x; int y; };
    void main() { Point p; }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_complex_init_expression():
    """Test variable initialized with expression"""
    source = "void main() { auto result = 10 + 20 * 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_var_function_call_init():
    """Test variable initialized with function call"""
    source = """
    int getValue() { return 42; }
    void main() { auto x = getValue(); }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== STATEMENT TESTS (12 tests) ==========

def test_stmt_assignment():
    """Test assignment statement"""
    source = "void main() { int x; x = 5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_assignment_with_expression():
    """Test assignment with expression"""
    source = "void main() { int x; x = 5 + 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_if():
    """Test if statement"""
    source = "void main() { int x = 5; if (x > 0) { } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_if_else():
    """Test if-else statement"""
    source = "void main() { int x = 5; if (x > 0) { } else { } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_while():
    """Test while loop"""
    source = "void main() { int x = 0; while (x < 10) { x++; } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_for():
    """Test for loop"""
    source = "void main() { int i; for (i = 0; i < 10; i++) { } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_switch():
    """Test switch statement"""
    source = """
    void main() {
        int x = 1;
        switch (x) {
            case 1: break;
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_break():
    """Test break statement"""
    source = "void main() { while (1) { break; } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_continue():
    """Test continue statement"""
    source = "void main() { while (1) { continue; } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_return():
    """Test return statement"""
    source = "int getValue() { return 42; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_return_void():
    """Test return in void function"""
    source = "void main() { return; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_stmt_block():
    """Test block statement"""
    source = "void main() { { int x = 5; } }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== EXPRESSION TESTS (12 tests) ==========

def test_expr_arithmetic_add():
    """Test addition expression"""
    source = "void main() { auto x = 5 + 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_arithmetic_subtract():
    """Test subtraction expression"""
    source = "void main() { auto x = 10 - 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_arithmetic_multiply():
    """Test multiplication expression"""
    source = "void main() { auto x = 5 * 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_arithmetic_divide():
    """Test division expression"""
    source = "void main() { auto x = 15 / 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_arithmetic_modulus():
    """Test modulus expression"""
    source = "void main() { auto x = 10 % 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_comparison_equal():
    """Test equality comparison"""
    source = "void main() { auto x = 5 == 5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_comparison_not_equal():
    """Test not equal comparison"""
    source = "void main() { auto x = 5 != 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_comparison_less():
    """Test less than comparison"""
    source = "void main() { auto x = 3 < 5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_comparison_greater():
    """Test greater than comparison"""
    source = "void main() { auto x = 5 > 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_logical_and():
    """Test logical AND"""
    source = "void main() { auto x = 1 && 1; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_logical_or():
    """Test logical OR"""
    source = "void main() { auto x = 0 || 1; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_expr_logical_not():
    """Test logical NOT"""
    source = "void main() { auto x = !1; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== UNARY OPERATOR TESTS (6 tests) ==========

def test_unary_minus():
    """Test unary minus"""
    source = "void main() { auto x = -5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_unary_plus():
    """Test unary plus"""
    source = "void main() { auto x = +5; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_unary_not():
    """Test logical NOT"""
    source = "void main() { auto x = !1; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_prefix_increment():
    """Test prefix increment"""
    source = "void main() { int x = 5; ++x; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_prefix_decrement():
    """Test prefix decrement"""
    source = "void main() { int x = 5; --x; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_postfix_increment():
    """Test postfix increment"""
    source = "void main() { int x = 5; x++; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== STRUCT INITIALIZATION TESTS (6 tests) ==========

def test_struct_init_simple():
    """Test struct initialization"""
    source = """
    struct Point { int x; int y; };
    void main() { Point p; p.x = 10; }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_init_empty():
    """Test struct initialization with no values"""
    source = """
    struct Empty { };
    void main() { Empty e; }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_init_multiple_types():
    """Test struct init with different types"""
    source = """
    struct Data { int i; float f; string s; };
    void main() { Data d; d.i = 5; }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_member_access():
    """Test struct member access"""
    source = """
    struct Point { int x; int y; };
    void main() {
        Point p;
        auto val = p.x;
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_member_assignment():
    """Test struct member assignment"""
    source = """
    struct Point { int x; int y; };
    void main() {
        Point p;
        p.x = 10;
        p.y = 20;
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_struct_nested_member():
    """Test nested struct member access"""
    source = """
    struct Point { int x; int y; };
    struct Circle { Point center; float radius; };
    void main() {
        Circle c;
        auto x = c.center.x;
    }
    """
    parser = Parser(source)
    result = parser.parse()
    # This should parse successfully with the grammar
    assert result == "success"

# ========== FUNCTION CALL TESTS (6 tests) ==========

def test_function_call_no_params():
    """Test function call without parameters"""
    source = """
    int getValue() { return 42; }
    void main() { auto x = getValue(); }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_call_single_param():
    """Test function call with single parameter"""
    source = """
    void printInt(int x) { }
    void main() { printInt(42); }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_call_multiple_params():
    """Test function call with multiple parameters"""
    source = """
    int add(int x, int y) { return x + y; }
    void main() { auto sum = add(5, 3); }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_call_nested():
    """Test nested function calls"""
    source = """
    int getValue() { return 42; }
    void printInt(int x) { }
    void main() { printInt(getValue()); }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_call_as_argument():
    """Test function call as argument to another function"""
    source = """
    int getValue() { return 42; }
    int add(int x, int y) { return x + y; }
    void main() { auto result = add(getValue(), 10); }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_function_call_in_expression():
    """Test function call in expression"""
    source = """
    int getValue() { return 42; }
    void main() { auto x = getValue() + 8; }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== CONTROL FLOW TESTS (8 tests) ==========

def test_nested_if():
    """Test nested if statements"""
    source = """
    void main() {
        int x = 5;
        if (x > 0) {
            if (x > 10) { }
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_nested_while():
    """Test nested while loops"""
    source = """
    void main() {
        int x = 0;
        while (x < 5) {
            int y = 0;
            while (y < 3) {
                y++;
            }
            x++;
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_if_else_chain():
    """Test if-else-if chain"""
    source = """
    void main() {
        int x = 5;
        if (x < 0) { } else if (x == 0) { } else { }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_switch_multiple_cases():
    """Test switch with multiple cases"""
    source = """
    void main() {
        int x = 1;
        switch (x) {
            case 1: break;
            case 2: break;
            case 3: break;
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_switch_with_default():
    """Test switch with default case"""
    source = """
    void main() {
        int x = 1;
        switch (x) {
            case 1: break;
            default: break;
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_for_loop_with_auto():
    """Test for loop with auto variable"""
    source = """
    void main() {
        auto i; for (i = 0; i < 10; i++) { }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_while_with_complex_condition():
    """Test while with complex condition"""
    source = """
    void main() {
        int x = 0;
        while (x > 0 && x < 100) {
            x++;
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_for_with_multiple_init():
    """Test for with multiple statements in loop"""
    source = """
    void main() {
        int i; for (i = 0; i < 10; i++) {
            int x = i;
            x = x + 1;
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== OPERATOR PRECEDENCE TESTS (6 tests) ==========

def test_precedence_arithmetic():
    """Test arithmetic operator precedence"""
    source = "void main() { auto x = 2 + 3 * 4; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_precedence_comparison():
    """Test comparison operator precedence"""
    source = "void main() { auto x = 5 > 3 && 2 < 4; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_precedence_mixed():
    """Test mixed operator precedence"""
    source = "void main() { auto x = 1 + 2 * 3 == 7; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_precedence_unary_first():
    """Test unary operators higher precedence"""
    source = "void main() { auto x = -5 * 3; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_precedence_logical():
    """Test logical operator precedence"""
    source = "void main() { auto x = 1 && 0 || 1; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_parentheses_override():
    """Test parentheses override precedence"""
    source = "void main() { auto x = (2 + 3) * 4; }"
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

# ========== COMPLEX PROGRAMS TESTS (2 tests) ==========

def test_complex_program_1():
    """Test complex program with structs and functions"""
    source = """
    struct Point {
        int x;
        int y;
    };
    
    int distance(Point p1, Point p2) {
        auto dx = p1.x - p2.x;
        auto dy = p1.y - p2.y;
        auto result = dx * dx + dy * dy;
        return result;
    }
    
    void main() {
        Point a; a.x = 0; a.y = 0;
        Point b; b.x = 3; b.y = 4;
        auto d = distance(a, b);
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

def test_complex_program_2():
    """Test complex program with nested control flow"""
    source = """
    int fibonacci(int n) {
        if (n <= 1) {
            return n;
        }
        return fibonacci(n - 1) + fibonacci(n - 2);
    }
    
    void main() {
        int sum = 0;
        for (int i = 0; i < 10; i++) {
            sum = sum + fibonacci(i);
        }
    }
    """
    parser = Parser(source)
    result = parser.parse()
    assert result == "success"

