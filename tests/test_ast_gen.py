import pytest
from tests.utils import ASTGenerator

def check_ast(source, expected):
    """Hàm hỗ trợ kiểm tra AST"""
    generated = str(ASTGenerator(source).generate())
    if generated != expected:
        print(f"\nSOURCE: {source}")
        print(f"EXPECTED: {expected}")
        print(f"ACTUAL:   {generated}")
    assert generated == expected

# =========================================================================
# 1. KHAI BÁO CƠ BẢN & KIỂU DỮ LIỆU
# =========================================================================

def test_simple_var_decl():
    # SỬA: Biến phải nằm trong hàm vì Grammar không hỗ trợ biến toàn cục
    input = """
        void main() {
            int x;
            float y;
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), x), VarDecl(FloatType(), y)]))])"
    check_ast(input, expect)

def test_var_decl_init():
    input = """
        void main() {
            int a = 10;
            string s = "hello";
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), a = IntLiteral(10)), VarDecl(StringType(), s = StringLiteral('hello'))]))])"
    check_ast(input, expect)

def test_auto_inference():
    input = "void main() { auto z = 1.5; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, z = FloatLiteral(1.5))]))])"
    check_ast(input, expect)

def test_const_literals():
    input = """
        void main() {
            100;
            2.5;
            "string";
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(IntLiteral(100)), ExprStmt(FloatLiteral(2.5)), ExprStmt(StringLiteral('string'))]))])"
    check_ast(input, expect)

# =========================================================================
# 2. HÀM (FUNCTIONS)
# =========================================================================

def test_func_void_no_param():
    input = "void test() {}"
    expect = "Program([FuncDecl(VoidType(), test, [], BlockStmt([]))])"
    check_ast(input, expect)

def test_func_return_params():
    input = "int add(int a, float b) { return a; }"
    # SỬA: Thêm chữ 'return' vào chuỗi mong đợi (do nodes.py định nghĩa thế)
    expect = "Program([FuncDecl(IntType(), add, [Param(IntType(), a), Param(FloatType(), b)], BlockStmt([ReturnStmt(return Identifier(a))]))])"
    check_ast(input, expect)

def test_func_call():
    input = """
        void main() {
            print(1, "test");
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(FuncCall(print, [IntLiteral(1), StringLiteral('test')]))]))])"
    check_ast(input, expect)

# =========================================================================
# 3. BIỂU THỨC & THỨ TỰ ƯU TIÊN
# =========================================================================

def test_binary_op_simple():
    input = "void main() { 1 + 2; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(IntLiteral(1), +, IntLiteral(2)))]))])"
    check_ast(input, expect)

def test_precedence_mul_add():
    input = "void main() { 1 + 2 * 3; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(IntLiteral(1), +, BinaryOp(IntLiteral(2), *, IntLiteral(3))))]))])"
    check_ast(input, expect)

def test_precedence_parentheses():
    input = "void main() { (1 + 2) * 3; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(IntLiteral(1), +, IntLiteral(2)), *, IntLiteral(3)))]))])"
    check_ast(input, expect)

def test_relational_logic():
    input = "void main() { a > b && c <= d; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), >, Identifier(b)), &&, BinaryOp(Identifier(c), <=, Identifier(d))))]))])"
    check_ast(input, expect)

def test_unary_ops():
    input = "void main() { -a; !b; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(-Identifier(a))), ExprStmt(PrefixOp(!Identifier(b)))]))])"
    check_ast(input, expect)

def test_postfix_ops():
    input = "void main() { x++; y--; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PostfixOp(Identifier(x)++)), ExprStmt(PostfixOp(Identifier(y)--))]))])"
    check_ast(input, expect)

def test_assignment_expr():
    input = "void main() { a = b = 5; }"
    # A top-level assignment statement should be an AssignStmt for consistency.
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([AssignStmt(AssignExpr(Identifier(a) = AssignExpr(Identifier(b) = IntLiteral(5))))]))])"
    check_ast(input, expect)

# =========================================================================
# 4. CẤU TRÚC ĐIỀU KHIỂN (CONTROL FLOW)
# =========================================================================

def test_if_stmt():
    input = "void main() { if (x > 0) x = 1; }"
    # Thân hàm if là một câu lệnh gán (assignment statement)
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if BinaryOp(Identifier(x), >, IntLiteral(0)) then AssignStmt(AssignExpr(Identifier(x) = IntLiteral(1))))]))])"
    check_ast(input, expect)

def test_if_else_stmt():
    input = "void main() { if (true) return; else break; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(true) then ReturnStmt(return), else BreakStmt())]))])"
    check_ast(input, expect)

def test_while_stmt():
    input = "void main() { while (i < 10) i++; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while BinaryOp(Identifier(i), <, IntLiteral(10)) do ExprStmt(PostfixOp(Identifier(i)++)))]))])"
    check_ast(input, expect)

def test_for_stmt_full():
    # Vòng lặp for với đầy đủ các phần
    input = "void main() { for (int i = 0; i < 10; i++) {} }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); BinaryOp(Identifier(i), <, IntLiteral(10)); PostfixOp(Identifier(i)++) do BlockStmt([]))]))])"
    check_ast(input, expect)

def test_for_stmt_empty():
    input = "void main() { for (;;) break; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for None; None; None do BreakStmt())]))])"
    check_ast(input, expect)

def test_switch_case():
    input = """
        void main() {
            switch(x) {
                case 1: break;
                default: return;
            }
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): [BreakStmt()])], default DefaultStmt(default: [ReturnStmt(return)]))]))])"
    check_ast(input, expect)

# =========================================================================
# 5. STRUCT & TRUY CẬP THÀNH VIÊN
# =========================================================================

def test_struct_decl():
    input = """
        struct Point {
            int x;
            int y;
        };
    """
    expect = "Program([StructDecl(Point, [MemberDecl(IntType(), x), MemberDecl(IntType(), y)])])"
    check_ast(input, expect)

def test_struct_literal():
    input = "void main() { Point{1, 2}; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(StructLiteral({IntLiteral(1), IntLiteral(2)}))]))])"
    check_ast(input, expect)

def test_member_access():
    input = "void main() { p.x = 10; }"
    # Phép gán cho thành viên struct là một AssignStmt
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([AssignStmt(AssignExpr(MemberAccess(Identifier(p).x) = IntLiteral(10)))]))])"
    check_ast(input, expect)

def test_nested_member_access():
    input = "void main() { rect.p1.x; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(MemberAccess(MemberAccess(Identifier(rect).p1).x))]))])"
    check_ast(input, expect)
    
def test_block_scope():
    input = "void main() { { int x; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([BlockStmt([VarDecl(IntType(), x)])]))])"
    check_ast(input, expect)

# =========================================================================
# 6. MORE DECLARATION & TYPE TESTS (10 tests)
# =========================================================================

def test_var_decl_no_init_multiple():
    input = "void main() { int a; float b; string c; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), a), VarDecl(FloatType(), b), VarDecl(StringType(), c)]))])"
    check_ast(input, expect)

def test_auto_with_func_call():
    input = "int get_val() {} void main() { auto x = get_val(); }"
    expect = "Program([FuncDecl(IntType(), get_val, [], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, x = FuncCall(get_val, []))]))])"
    check_ast(input, expect)

def test_auto_with_complex_expr():
    input = "void main() { auto y = 1 + 2 * 3; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, y = BinaryOp(IntLiteral(1), +, BinaryOp(IntLiteral(2), *, IntLiteral(3))))]))])"
    check_ast(input, expect)

def test_struct_type_var_decl():
    input = "struct Point {}; void main() { Point p; }"
    expect = "Program([StructDecl(Point, []), FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StructType(Point), p)]))])"
    check_ast(input, expect)

def test_struct_type_var_decl_with_init():
    input = "struct Point {}; void main() { Point p = {1, 2}; }"
    expect = "Program([StructDecl(Point, []), FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StructType(Point), p = StructLiteral({IntLiteral(1), IntLiteral(2)}))]))])"
    check_ast(input, expect)

def test_var_decl_in_separate_blocks():
    input = "void main() { { int x; } { float y; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([BlockStmt([VarDecl(IntType(), x)]), BlockStmt([VarDecl(FloatType(), y)])]))])"
    check_ast(input, expect)

def test_var_decl_long_name():
    input = "void main() { int a_very_long_variable_name = 100; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), a_very_long_variable_name = IntLiteral(100))]))])"
    check_ast(input, expect)

def test_var_decl_shadowing_in_inner_scope():
    input = "void main() { int x = 1; { float x = 2.0; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), x = IntLiteral(1)), BlockStmt([VarDecl(FloatType(), x = FloatLiteral(2.0))])]))])"
    check_ast(input, expect)

def test_auto_without_init():
    input = "void main() { auto x; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, x)]))])"
    check_ast(input, expect)

def test_all_primitive_types_decl():
    input = "void main() { int i; float f; string s; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), i), VarDecl(FloatType(), f), VarDecl(StringType(), s)]))])"
    check_ast(input, expect)

# =========================================================================
# 7. MORE FUNCTION TESTS (10 tests)
# =========================================================================

def test_func_inferred_return_type():
    input = "my_func() { return 1; }"
    expect = "Program([FuncDecl(auto, my_func, [], BlockStmt([ReturnStmt(return IntLiteral(1))]))])"
    check_ast(input, expect)

def test_func_with_many_params():
    input = "void process(int a, float b, string c, int d) {}"
    expect = "Program([FuncDecl(VoidType(), process, [Param(IntType(), a), Param(FloatType(), b), Param(StringType(), c), Param(IntType(), d)], BlockStmt([]))])"
    check_ast(input, expect)

def test_func_with_struct_param():
    input = "struct Data {}; void process(Data d) {}"
    expect = "Program([StructDecl(Data, []), FuncDecl(VoidType(), process, [Param(StructType(Data), d)], BlockStmt([]))])"
    check_ast(input, expect)

def test_func_returning_struct():
    input = "struct Point {}; Point create() { return {0,0}; }"
    expect = "Program([StructDecl(Point, []), FuncDecl(StructType(Point), create, [], BlockStmt([ReturnStmt(return StructLiteral({IntLiteral(0), IntLiteral(0)}))]))])"
    check_ast(input, expect)

def test_func_call_with_expr_args():
    input = "void foo(int a) {} void main() { foo(1 + 2); }"
    expect = "Program([FuncDecl(VoidType(), foo, [Param(IntType(), a)], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(FuncCall(foo, [BinaryOp(IntLiteral(1), +, IntLiteral(2))]))]))])"
    check_ast(input, expect)

def test_nested_func_calls():
    input = "int a() {} int b(int x) {} void main() { b(a()); }"
    expect = "Program([FuncDecl(IntType(), a, [], BlockStmt([])), FuncDecl(IntType(), b, [Param(IntType(), x)], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(FuncCall(b, [FuncCall(a, [])]))]))])"
    check_ast(input, expect)

def test_recursive_func_call():
    input = "int fib(int n) { return fib(n-1); }"
    expect = "Program([FuncDecl(IntType(), fib, [Param(IntType(), n)], BlockStmt([ReturnStmt(return FuncCall(fib, [BinaryOp(Identifier(n), -, IntLiteral(1))]))]))])"
    check_ast(input, expect)

def test_func_call_as_condition():
    input = "int check() {} void main() { if (check()) {} }"
    expect = "Program([FuncDecl(IntType(), check, [], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if FuncCall(check, []) then BlockStmt([]))]))])"
    check_ast(input, expect)

def test_empty_main_function():
    input = "void main() {}"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([]))])"
    check_ast(input, expect)

def test_func_with_mixed_param_types():
    input = "struct Point {}; void foo(int a, Point p, string s) {}"
    expect = "Program([StructDecl(Point, []), FuncDecl(VoidType(), foo, [Param(IntType(), a), Param(StructType(Point), p), Param(StringType(), s)], BlockStmt([]))])"
    check_ast(input, expect)

# =========================================================================
# 8. MORE EXPRESSION TESTS (20 tests)
# =========================================================================

def test_all_arithmetic_ops():
    input = "void main() { a + b - c * d / e % f; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), -, BinaryOp(BinaryOp(BinaryOp(Identifier(c), *, Identifier(d)), /, Identifier(e)), %, Identifier(f))))]))])"
    check_ast(input, expect)

def test_all_relational_ops():
    input = "void main() { a < b > c <= d >= e; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(BinaryOp(BinaryOp(Identifier(a), <, Identifier(b)), >, Identifier(c)), <=, Identifier(d)), >=, Identifier(e)))]))])"
    check_ast(input, expect)

def test_all_equality_ops():
    input = "void main() { a == b != c; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), ==, Identifier(b)), !=, Identifier(c)))]))])"
    check_ast(input, expect)

def test_all_logical_ops():
    input = "void main() { a && b || c; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), &&, Identifier(b)), ||, Identifier(c)))]))])"
    check_ast(input, expect)

def test_precedence_logical_vs_relational():
    input = "void main() { a > b && c < d; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), >, Identifier(b)), &&, BinaryOp(Identifier(c), <, Identifier(d))))]))])"
    check_ast(input, expect)

def test_precedence_arithmetic_vs_relational():
    input = "void main() { a + b > c - d; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), +, Identifier(b)), >, BinaryOp(Identifier(c), -, Identifier(d))))]))])"
    check_ast(input, expect)

def test_left_associativity_add():
    input = "void main() { a - b + c; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(BinaryOp(Identifier(a), -, Identifier(b)), +, Identifier(c)))]))])"
    check_ast(input, expect)

def test_unary_plus_op():
    input = "void main() { +a; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(+Identifier(a)))]))])"
    check_ast(input, expect)

def test_prefix_increment():
    input = "void main() { ++a; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(++Identifier(a)))]))])"
    check_ast(input, expect)

def test_prefix_decrement():
    input = "void main() { --a; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(--Identifier(a)))]))])"
    check_ast(input, expect)

def test_assignment_as_expression():
    input = "void main() { int x; x = (a = 5) + 2; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), x), AssignStmt(AssignExpr(Identifier(x) = BinaryOp(AssignExpr(Identifier(a) = IntLiteral(5)), +, IntLiteral(2))))]))])"
    check_ast(input, expect)

def test_complex_nested_expr():
    input = "void main() { -(a + b) * (c || !d); }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(PrefixOp(-BinaryOp(Identifier(a), +, Identifier(b))), *, BinaryOp(Identifier(c), ||, PrefixOp(!Identifier(d)))))]))])"
    check_ast(input, expect)

def test_expr_with_func_call():
    input = "int foo() {} void main() { 1 + foo(); }"
    expect = "Program([FuncDecl(IntType(), foo, [], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(IntLiteral(1), +, FuncCall(foo, [])))]))])"
    check_ast(input, expect)

def test_expr_with_member_access():
    input = "void main() { p.x + p.y; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(MemberAccess(Identifier(p).x), +, MemberAccess(Identifier(p).y)))]))])"
    check_ast(input, expect)

def test_string_literal_in_expr():
    input = 'void main() { "a" == "b"; }'
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(StringLiteral('a'), ==, StringLiteral('b')))]))])"
    check_ast(input, expect)

def test_float_literal_in_expr():
    input = "void main() { 1.5 * 2.0; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(FloatLiteral(1.5), *, FloatLiteral(2.0)))]))])"
    check_ast(input, expect)

def test_identifier_as_full_expr():
    input = "void main() { some_var; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(Identifier(some_var))]))])"
    check_ast(input, expect)

def test_chained_member_access_in_expr():
    input = "void main() { a.b.c + 1; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(BinaryOp(MemberAccess(MemberAccess(Identifier(a).b).c), +, IntLiteral(1)))]))])"
    check_ast(input, expect)

def test_parenthesized_identifier():
    input = "void main() { (x); }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(Identifier(x))]))])"
    check_ast(input, expect)

def test_assignment_to_member_access():
    input = "void main() { p.x = 1; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([AssignStmt(AssignExpr(MemberAccess(Identifier(p).x) = IntLiteral(1)))]))])"
    check_ast(input, expect)

# =========================================================================
# 9. MORE CONTROL FLOW TESTS (15 tests)
# =========================================================================

def test_if_no_braces():
    input = "void main() { if (true) return; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(true) then ReturnStmt(return))]))])"
    check_ast(input, expect)

def test_if_else_no_braces():
    input = "void main() { if (x) a=1; else a=2; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(x) then AssignStmt(AssignExpr(Identifier(a) = IntLiteral(1))), else AssignStmt(AssignExpr(Identifier(a) = IntLiteral(2))))]))])"
    check_ast(input, expect)

def test_if_else_if_chain():
    input = "void main() { if (c1) s1; else if (c2) s2; else s3; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(c1) then ExprStmt(Identifier(s1)), else IfStmt(if Identifier(c2) then ExprStmt(Identifier(s2)), else ExprStmt(Identifier(s3))))]))])"
    check_ast(input, expect)

def test_nested_if_else():
    input = "void main() { if (c1) { if (c2) s1; else s2; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(c1) then BlockStmt([IfStmt(if Identifier(c2) then ExprStmt(Identifier(s1)), else ExprStmt(Identifier(s2)))]))]))])"
    check_ast(input, expect)

def test_while_no_braces():
    input = "void main() { while (true) continue; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while Identifier(true) do ContinueStmt())]))])"
    check_ast(input, expect)

def test_while_with_break_continue():
    input = "void main() { while(true) { break; continue; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while Identifier(true) do BlockStmt([BreakStmt(), ContinueStmt()]))]))])"
    check_ast(input, expect)

def test_for_with_break_continue():
    input = "void main() { for(;;) { break; continue; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for None; None; None do BlockStmt([BreakStmt(), ContinueStmt()]))]))])"
    check_ast(input, expect)

def test_for_init_assign():
    input = "void main() { int i; for (i = 0; ; ) {} }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), i), ForStmt(for AssignExpr(Identifier(i) = IntLiteral(0)); None; None do BlockStmt([]))]))])"
    check_ast(input, expect)

def test_for_no_init():
    input = "void main() { int i; for (; i < 10; i++) {} }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), i), ForStmt(for None; BinaryOp(Identifier(i), <, IntLiteral(10)); PostfixOp(Identifier(i)++) do BlockStmt([]))]))])"
    check_ast(input, expect)

def test_for_no_condition():
    input = "void main() { for (int i = 0; ; i++) {} }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); None; PostfixOp(Identifier(i)++) do BlockStmt([]))]))])"
    check_ast(input, expect)

def test_for_no_update():
    input = "void main() { for (int i = 0; i < 10; ) {} }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); BinaryOp(Identifier(i), <, IntLiteral(10)); None do BlockStmt([]))]))])"
    check_ast(input, expect)

def test_switch_multiple_cases():
    input = "void main() { switch(x) { case 1: s1; case 2: s2; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): [ExprStmt(Identifier(s1))]), CaseStmt(case IntLiteral(2): [ExprStmt(Identifier(s2))])])]))])"
    check_ast(input, expect)

def test_switch_fallthrough():
    input = "void main() { switch(x) { case 1: case 2: s1; break; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): []), CaseStmt(case IntLiteral(2): [ExprStmt(Identifier(s1)), BreakStmt()])])]))])"
    check_ast(input, expect)

def test_switch_no_default():
    input = "void main() { switch(x) { case 1: break; } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): [BreakStmt()])])]))])"
    check_ast(input, expect)

def test_return_with_expression():
    input = "int main() { return 1 + 2; }"
    expect = "Program([FuncDecl(IntType(), main, [], BlockStmt([ReturnStmt(return BinaryOp(IntLiteral(1), +, IntLiteral(2)))]))])"
    check_ast(input, expect)

# =========================================================================
# 10. MORE STRUCT TESTS (10 tests)
# =========================================================================

def test_empty_struct_decl():
    input = "struct Empty {};"
    expect = "Program([StructDecl(Empty, [])])"
    check_ast(input, expect)

def test_struct_with_struct_member():
    input = "struct A {}; struct B { A a; int x; };"
    expect = "Program([StructDecl(A, []), StructDecl(B, [MemberDecl(StructType(A), a), MemberDecl(IntType(), x)])])"
    check_ast(input, expect)

def test_struct_decl_and_usage():
    input = "struct Point {int x;}; void main() { Point p; p.x = 1; }"
    expect = "Program([StructDecl(Point, [MemberDecl(IntType(), x)]), FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StructType(Point), p), AssignStmt(AssignExpr(MemberAccess(Identifier(p).x) = IntLiteral(1)))]))])"
    check_ast(input, expect)

def test_empty_struct_literal():
    input = "void main() { {}; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(StructLiteral({}))]))])"
    check_ast(input, expect)

def test_struct_literal_with_expressions():
    input = "void main() { {1, 2+3, f()}; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(StructLiteral({IntLiteral(1), BinaryOp(IntLiteral(2), +, IntLiteral(3)), FuncCall(f, [])}))]))])"
    check_ast(input, expect)

def test_assign_struct_literal_to_var():
    input = "void main() { auto p = {1, 2}; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, p = StructLiteral({IntLiteral(1), IntLiteral(2)}))]))])"
    check_ast(input, expect)

def test_member_access_on_func_call_result():
    input = "struct Point {int x;}; Point f() {} void main() { f().x; }"
    expect = "Program([StructDecl(Point, [MemberDecl(IntType(), x)]), FuncDecl(StructType(Point), f, [], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(MemberAccess(FuncCall(f, []).x))]))])"
    check_ast(input, expect)

def test_pass_struct_to_function():
    input = "struct Point {}; void foo(Point p) {} void main() { Point p_inst; foo(p_inst); }"
    expect = "Program([StructDecl(Point, []), FuncDecl(VoidType(), foo, [Param(StructType(Point), p)], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StructType(Point), p_inst), ExprStmt(FuncCall(foo, [Identifier(p_inst)]))]))])"
    check_ast(input, expect)

def test_return_struct_from_function():
    input = "struct Point {}; Point foo() {} void main() { auto p = foo(); }"
    expect = "Program([StructDecl(Point, []), FuncDecl(StructType(Point), foo, [], BlockStmt([])), FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, p = FuncCall(foo, []))]))])"
    check_ast(input, expect)

def test_assign_to_nested_struct_member():
    input = "void main() { a.b.c = 1; }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([AssignStmt(AssignExpr(MemberAccess(MemberAccess(Identifier(a).b).c) = IntLiteral(1)))]))])"
    check_ast(input, expect)

# =========================================================================
# 11. COMPLEX & MISC TESTS (10 tests)
# =========================================================================

def test_program_with_only_structs():
    input = "struct A {}; struct B {};"
    expect = "Program([StructDecl(A, []), StructDecl(B, [])])"
    check_ast(input, expect)

def test_program_with_comments_and_whitespace():
    input = '''
        // My program
        void main() { /*
            Block comment
        */
            int x = 1; // line comment
        }
    '''
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), x = IntLiteral(1))]))])"
    check_ast(input, expect)

def test_fibonacci_recursive():
    input = """
        int fib(int n) {
            if (n <= 1) return n;
            return fib(n-1) + fib(n-2);
        }
    """
    expect = "Program([FuncDecl(IntType(), fib, [Param(IntType(), n)], BlockStmt([IfStmt(if BinaryOp(Identifier(n), <=, IntLiteral(1)) then ReturnStmt(return Identifier(n))), ReturnStmt(return BinaryOp(FuncCall(fib, [BinaryOp(Identifier(n), -, IntLiteral(1))]), +, FuncCall(fib, [BinaryOp(Identifier(n), -, IntLiteral(2))])))]))])"
    check_ast(input, expect)

def test_factorial_iterative():
    input = """
        int fact(int n) {
            int res = 1;
            for (int i = 2; i <= n; i++) {
                res = res * i;
            }
            return res;
        }
    """
    expect = "Program([FuncDecl(IntType(), fact, [Param(IntType(), n)], BlockStmt([VarDecl(IntType(), res = IntLiteral(1)), ForStmt(for VarDecl(IntType(), i = IntLiteral(2)); BinaryOp(Identifier(i), <=, Identifier(n)); PostfixOp(Identifier(i)++) do BlockStmt([AssignStmt(AssignExpr(Identifier(res) = BinaryOp(Identifier(res), *, Identifier(i))))])), ReturnStmt(return Identifier(res))]))])"
    check_ast(input, expect)

def test_deeply_nested_blocks():
    input = "void main() { { { { int x; } } } }"
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([BlockStmt([BlockStmt([BlockStmt([VarDecl(IntType(), x)])])])]))])"
    check_ast(input, expect)

def test_expr_spanning_multiple_lines():
    input = """
        void main() {
            auto x = 1 +
                     2 *
                     3;
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, x = BinaryOp(IntLiteral(1), +, BinaryOp(IntLiteral(2), *, IntLiteral(3))))]))])"
    check_ast(input, expect)

def test_switch_inside_for_loop():
    input = """
        void main() {
            for (int i=0; i<3; i++) {
                switch(i) {
                    case 0: break;
                }
            }
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); BinaryOp(Identifier(i), <, IntLiteral(3)); PostfixOp(Identifier(i)++) do BlockStmt([SwitchStmt(switch Identifier(i) cases [CaseStmt(case IntLiteral(0): [BreakStmt()])])]))]))])"
    check_ast(input, expect)

def test_for_loop_inside_while():
    input = """
        void main() {
            while(true) {
                for(;;) {
                    break;
                }
            }
        }
    """
    expect = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while Identifier(true) do BlockStmt([ForStmt(for None; None; None do BlockStmt([BreakStmt()]))]))]))])"
    check_ast(input, expect)

def test_complex_return_statement():
    input = "int main() { return foo(a+b, c.d); }"
    expect = "Program([FuncDecl(IntType(), main, [], BlockStmt([ReturnStmt(return FuncCall(foo, [BinaryOp(Identifier(a), +, Identifier(b)), MemberAccess(Identifier(c).d)]))]))])"
    check_ast(input, expect)

def test_full_program_with_all_features():
    input = """
        struct Point { int x; int y; };
        int main(string arg) {
            Point p;
            p.x = 10;
            for (auto i = 0; i < p.x; i++) {
                if (i % 2 == 0) {
                    continue;
                }
            }
            return 0;
        }
    """
    expect = "Program([StructDecl(Point, [MemberDecl(IntType(), x), MemberDecl(IntType(), y)]), FuncDecl(IntType(), main, [Param(StringType(), arg)], BlockStmt([VarDecl(StructType(Point), p), AssignStmt(AssignExpr(MemberAccess(Identifier(p).x) = IntLiteral(10))), ForStmt(for VarDecl(auto, i = IntLiteral(0)); BinaryOp(Identifier(i), <, MemberAccess(Identifier(p).x)); PostfixOp(Identifier(i)++) do BlockStmt([IfStmt(if BinaryOp(BinaryOp(Identifier(i), %, IntLiteral(2)), ==, IntLiteral(0)) then BlockStmt([ContinueStmt()]))])), ReturnStmt(return IntLiteral(0))]))])"
    check_ast(input, expect)