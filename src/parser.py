from typing import List, Tuple
from src.ast import Literal, Symbol, ListExpr


class ParseError(Exception):
    pass


def is_int_token(token: str) -> bool:
    if token.startswith(("+", "-")):
        return len(token) > 1 and token[1:].isdigit()
    return token.isdigit()


# 將 token 串轉為多個頂層 AST 節點
# 採一遍掃描：每次呼叫 _parse_expr 會回傳一個節點與新的游標位置
def parse(tokens: List[str]) -> List:
    pos = 0
    exprs: List = []
    while pos < len(tokens):
        expr, pos = _parse_expr(tokens, pos)
        exprs.append(expr)
    return exprs


def _parse_expr(tokens: List[str], pos: int) -> Tuple[object, int]:
    if pos >= len(tokens):
        raise ParseError("syntax error")
    token = tokens[pos]
    if token == "(":
        items: List[object] = []
        pos += 1
        # 讀取一個清單表達式，直到遇到成對的 ')'
        while True:
            if pos >= len(tokens):
                raise ParseError("syntax error")
            if tokens[pos] == ")":
                return ListExpr(items), pos + 1
            # 遞迴處理下一個子節點
            item, pos = _parse_expr(tokens, pos)
            items.append(item)
    elif token == ")":
        raise ParseError("syntax error")
    else:
        # 基本元素：
        #   #t/#f → 布林
        #   數字字串 → int
        #   其餘以 Symbol 保存，交給求值階段查環境
        if token == "#t":
            return Literal(True), pos + 1
        if token == "#f":
            return Literal(False), pos + 1
        if is_int_token(token):
            return Literal(int(token)), pos + 1
        return Symbol(token), pos + 1

