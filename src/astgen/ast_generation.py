"""
AST Generation module for TyC programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""
from functools import reduce
from build.TyCVisitor import TyCVisitor
from build.TyCParser import TyCParser
from src.utils.nodes import *


class ASTGeneration(TyCVisitor):
    """AST Generation visitor for TyC language."""

    # Chương trình chính
    def visitProgram(self, ctx: TyCParser.ProgramContext):
        decls = []
        for i in range(ctx.getChildCount()):
            child = ctx.getChild(i)
            if isinstance(child, TyCParser.StructDeclContext):
                decls.append(self.visitStructDecl(child))
            elif isinstance(child, TyCParser.FuncDeclContext):
                decls.append(self.visitFuncDecl(child))
        return Program(decls)

    # Khai báo Struct
    def visitStructDecl(self, ctx: TyCParser.StructDeclContext):
        name = ctx.ID().getText()
        members = [self.visitStructMember(m) for m in ctx.structMember()]
        return StructDecl(name, members)

    def visitStructMember(self, ctx: TyCParser.StructMemberContext):
        typ = self.visitTypeSpec(ctx.typeSpec())
        name = ctx.ID().getText()
        return MemberDecl(typ, name)

    # Khai báo Hàm
    def visitFuncDecl(self, ctx: TyCParser.FuncDeclContext):
        return_type = self.visitTypeSpec(ctx.typeSpec()) if ctx.typeSpec() else None
        name = ctx.ID().getText()
        params = self.visitParamList(ctx.paramList()) if ctx.paramList() else []
        body_stmts = self.visitStmtList(ctx.stmtList())
        return FuncDecl(return_type, name, params, BlockStmt(body_stmts))

    def visitParamList(self, ctx: TyCParser.ParamListContext):
        ids = ctx.ID()
        types = ctx.typeSpec()
        params = []
        for t, i in zip(types, ids):
            params.append(Param(self.visitTypeSpec(t), i.getText()))
        return params

    # Hệ thống kiểu (Type System)
    def visitTypeSpec(self, ctx: TyCParser.TypeSpecContext):
        if ctx.INT(): return IntType()
        if ctx.FLOAT(): return FloatType()
        if ctx.STRING(): return StringType()
        if ctx.VOID(): return VoidType()
        if ctx.ID(): return StructType(ctx.ID().getText())

    # Statements
    def visitStmtList(self, ctx: TyCParser.StmtListContext):
        return [self.visit(s) for s in ctx.stmt()]

    def visitStmt(self, ctx: TyCParser.StmtContext):
        return self.visit(ctx.getChild(0))

    def visitVarDecl(self, ctx: TyCParser.VarDeclContext):
        name = ctx.ID().getText()
        init = self.visit(ctx.expr()) if ctx.expr() else None
        typ = None if ctx.AUTO() else self.visit(ctx.typeSpec())
        return VarDecl(typ, name, init)

    def visitAssignment(self, ctx: TyCParser.AssignmentContext):
        rhs = self.visit(ctx.expr())
        if ctx.DOT():
            obj = Identifier(ctx.ID(0).getText())
            member = ctx.ID(1).getText()
            lhs = MemberAccess(obj, member)
        else:
            lhs = Identifier(ctx.ID(0).getText())
        return AssignStmt(AssignExpr(lhs, rhs))

    def visitIfStmt(self, ctx: TyCParser.IfStmtContext):
        cond = self.visit(ctx.expr())
        then_stmt = self.visit(ctx.stmt(0))
        else_stmt = self.visit(ctx.stmt(1)) if ctx.stmt(1) else None
        return IfStmt(cond, then_stmt, else_stmt)

    def visitWhileStmt(self, ctx: TyCParser.WhileStmtContext):
        cond = self.visit(ctx.expr())
        body = self.visit(ctx.stmt())
        return WhileStmt(cond, body)

    def visitForStmt(self, ctx: TyCParser.ForStmtContext):
        init = self.visitForInit(ctx.forInit())
        cond = self.visit(ctx.expr()) if ctx.expr() else None
        update = self.visitForIncr(ctx.forIncr())
        body = self.visit(ctx.stmt())
        return ForStmt(init, cond, update, body)

    def visitForInit(self, ctx: TyCParser.ForInitContext):
        if ctx.getChildCount() == 0:
            return None
        if ctx.assignmentNoSemi():
             return self.visitAssignmentNoSemi(ctx.assignmentNoSemi())
        if ctx.AUTO() or ctx.typeSpec():
             name = ctx.ID().getText()
             init_val = self.visit(ctx.expr()) if ctx.expr() else None
             typ = None if ctx.AUTO() else self.visit(ctx.typeSpec())
             return VarDecl(typ, name, init_val)
        if ctx.expr():
             return self.visit(ctx.expr())
        return None

    def visitAssignmentNoSemi(self, ctx: TyCParser.AssignmentNoSemiContext):
        rhs = self.visit(ctx.expr())
        if ctx.DOT():
             lhs = MemberAccess(Identifier(ctx.ID(0).getText()), ctx.ID(1).getText())
        else:
             lhs = Identifier(ctx.ID(0).getText())
        return AssignExpr(lhs, rhs)

    def visitForIncr(self, ctx: TyCParser.ForIncrContext):
        if ctx.expr():
            return self.visit(ctx.expr())
        return None

    def visitSwitchStmt(self, ctx: TyCParser.SwitchStmtContext):
        expr = self.visit(ctx.expr())
        body = ctx.switchBody()
        cases = [self.visitCaseClause(c) for c in body.caseClause()]
        default = self.visitDefaultClause(body.defaultClause()) if body.defaultClause() else None
        return SwitchStmt(expr, cases, default)

    def visitCaseClause(self, ctx: TyCParser.CaseClauseContext):
        val = IntLiteral(int(ctx.INT_LIT().getText()))
        stmts = self.visitStmtList(ctx.stmtList())
        return CaseStmt(val, stmts)

    def visitDefaultClause(self, ctx: TyCParser.DefaultClauseContext):
        stmts = self.visitStmtList(ctx.stmtList())
        return DefaultStmt(stmts)
    
    def visitReturnStmt(self, ctx: TyCParser.ReturnStmtContext):
        expr = self.visit(ctx.expr()) if ctx.expr() else None
        return ReturnStmt(expr)

    def visitBreakStmt(self, ctx: TyCParser.BreakStmtContext):
        return BreakStmt()

    def visitContinueStmt(self, ctx: TyCParser.ContinueStmtContext):
        return ContinueStmt()
        
    def visitBlockStmt(self, ctx: TyCParser.BlockStmtContext):
        return BlockStmt(self.visitStmtList(ctx.stmtList()))

    def visitExprStmt(self, ctx: TyCParser.ExprStmtContext):
        expr = self.visit(ctx.expr())
        if isinstance(expr, AssignExpr):
            return AssignStmt(expr)
        return ExprStmt(expr)

    # Expressions
    def visitExpr(self, ctx: TyCParser.ExprContext):
        lhs = self.visit(ctx.logicalOr())
        if ctx.ASSIGN():
             rhs = self.visit(ctx.expr())
             return AssignExpr(lhs, rhs)
        return lhs

    def visitLogicalOr(self, ctx: TyCParser.LogicalOrContext):
        return self.handleBinary(ctx, ctx.logicalAnd())
        
    def visitLogicalAnd(self, ctx: TyCParser.LogicalAndContext):
        return self.handleBinary(ctx, ctx.equality())
        
    def visitEquality(self, ctx: TyCParser.EqualityContext):
        return self.handleBinary(ctx, ctx.relational())
        
    def visitRelational(self, ctx: TyCParser.RelationalContext):
        return self.handleBinary(ctx, ctx.additive())
        
    def visitAdditive(self, ctx: TyCParser.AdditiveContext):
        return self.handleBinary(ctx, ctx.multiplicative())
        
    def visitMultiplicative(self, ctx: TyCParser.MultiplicativeContext):
        return self.handleBinary(ctx, ctx.unary())

    def handleBinary(self, ctx, operands):
        res = self.visit(operands[0])
        for i in range(1, len(operands)):
             op = ctx.getChild(2*i - 1).getText()
             rhs = self.visit(operands[i])
             res = BinaryOp(res, op, rhs)
        return res

    def visitUnary(self, ctx: TyCParser.UnaryContext):
        res = self.visit(ctx.postfix())
        cnt = ctx.getChildCount() - 1 
        for i in range(cnt - 1, -1, -1):
             op = ctx.getChild(i).getText()
             res = PrefixOp(op, res)
        return res

    def visitPostfix(self, ctx: TyCParser.PostfixContext):
        p = self.visit(ctx.primary())
        start_idx = 1
        if ctx.DOT():
             member = ctx.ID().getText()
             p = MemberAccess(p, member)
             start_idx = 3 
             
        for i in range(start_idx, ctx.getChildCount()):
             op = ctx.getChild(i).getText()
             p = PostfixOp(op, p)
        return p

    def visitPrimary(self, ctx: TyCParser.PrimaryContext):
        if ctx.FLOAT_LIT():
             return FloatLiteral(float(ctx.FLOAT_LIT().getText()))
        if ctx.INT_LIT():
             return IntLiteral(int(ctx.INT_LIT().getText()))
        if ctx.STRING_LIT():
             return StringLiteral(ctx.STRING_LIT().getText())
        
        if ctx.L_PAREN() and ctx.expr():
             return self.visit(ctx.expr())
        
        if ctx.L_BRACE() and not ctx.ID():
             vals = self.visitInitList(ctx.initList()) if ctx.initList() else []
             return StructLiteral(vals)

        if ctx.ID():
             ids = ctx.ID()
             name = ids[0].getText()
             
             if ctx.L_PAREN():
                  args = self.visitArgList(ctx.argList()) if ctx.argList() else []
                  return FuncCall(name, args)
             elif ctx.L_BRACE():
                  vals = self.visitInitList(ctx.initList()) if ctx.initList() else []
                  return StructLiteral(vals)
             elif ctx.DOT():
                  member = ids[1].getText()
                  return MemberAccess(Identifier(name), member)
             else:
                  return Identifier(name)

    def visitArgList(self, ctx: TyCParser.ArgListContext):
        return [self.visit(e) for e in ctx.expr()]
        
    def visitInitList(self, ctx: TyCParser.InitListContext):
        return [self.visit(e) for e in ctx.expr()]