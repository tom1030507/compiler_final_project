from typing import Any, List
from src.ast import Literal, Symbol, ListExpr
from src.errors import SyntaxEvalError, TypeEvalError, LispError
from src import builtins


class Environment:
    def __init__(self, parent: "Environment | None" = None):
        # 巢狀環境鏈：未命中當前 env 時會往 parent 尋找
        self.parent = parent
        self.values: dict[str, Any] = {}

    def define(self, name: str, value: Any):
        # 在當前環境綁定名稱；不允許同層重複定義
        if name in self.values:
            raise SyntaxEvalError()
        self.values[name] = value

    def get(self, name: str) -> Any:
        if name in self.values:
            return self.values[name]
        if self.parent is not None:
            return self.parent.get(name)
        # 找不到時丟出語法求值錯誤
        raise SyntaxEvalError()


class Function:
    def __init__(self, params: List[str], body: List[Any], env: Environment):
        # 儲存參數名稱、函式主體以及定義時的閉包環境
        self.params = params
        self.body = body
        self.env = env

    def __call__(self, args: List[Any]) -> Any:
        if len(args) != len(self.params):
            raise SyntaxEvalError()
        # 呼叫時建立新的區域環境並套入引數（形成簡單閉包）
        local_env = Environment(self.env)
        for name, value in zip(self.params, args):
            local_env.define(name, value)
        result = None
        for expr in self.body:
            result = eval_expr(expr, local_env)
        return result


def initial_env() -> Environment:
    return Environment()


def eval_program(exprs: List[Any], env: Environment) -> Any:
    # 依序求值頂層表達式，回傳最後一個結果
    # REPL/批次模式共用同一環境，使後續表達式可見先前定義
    result = None
    for expr in exprs:
        result = eval_expr(expr, env)
    return result


def eval_expr(expr: Any, env: Environment) -> Any:
    # 依型態分派：
    #   Literal -> 直接回傳值
    #   Symbol  -> 往環境查變數
    #   ListExpr-> 視為函式或特殊表單
    if isinstance(expr, Literal):
        return expr.value
    if isinstance(expr, Symbol):
        return env.get(expr.name)
    if isinstance(expr, ListExpr):
        return _eval_list(expr.items, env)
    raise SyntaxEvalError()


def _eval_list(items: List[Any], env: Environment) -> Any:
    if not items:
        raise SyntaxEvalError()
    head = items[0]
    # 特殊表單：define/if/fun/and/or/not
    # 這些不會先求值 head（符號），而是直接依名稱分派
    if isinstance(head, Symbol) and head.name == "define":
        return _eval_define(items, env)
    if isinstance(head, Symbol) and head.name == "if":
        return _eval_if(items, env)
    if isinstance(head, Symbol) and head.name == "fun":
        return _eval_fun(items, env)
    if isinstance(head, Symbol) and head.name == "and":
        return _eval_and(items, env)
    if isinstance(head, Symbol) and head.name == "or":
        return _eval_or(items, env)
    if isinstance(head, Symbol) and head.name == "not":
        return _eval_not(items, env)
    # 內建函式：先求值所有參數，再呼叫對應表
    if isinstance(head, Symbol) and head.name in builtins.BUILTIN_TABLE:
        args = [eval_expr(arg, env) for arg in items[1:]]
        return builtins.BUILTIN_TABLE[head.name](args)
    # 一般函式呼叫：先求值 head（應得 callable），再求值所有參數
    func_value = eval_expr(head, env)
    args = [eval_expr(arg, env) for arg in items[1:]]
    if callable(func_value):
        return func_value(args)
    raise TypeEvalError("function", builtins.value_type_name(func_value))


def _eval_define(items: List[Any], env: Environment) -> Any:
    # (define <symbol> <expr>)：先求值 expr，再將結果綁定到當前 env
    if len(items) != 3:
        raise SyntaxEvalError()
    name_expr = items[1]
    if not isinstance(name_expr, Symbol):
        raise SyntaxEvalError()
    value = eval_expr(items[2], env)
    env.define(name_expr.name, value)
    return None


def _eval_if(items: List[Any], env: Environment) -> Any:
    # (if <cond> <then> <else>)：cond 必須為布林，依結果選一支求值
    if len(items) != 4:
        raise SyntaxEvalError()
    cond = eval_expr(items[1], env)
    if not isinstance(cond, bool):
        raise TypeEvalError("boolean", builtins.value_type_name(cond))
    branch = items[2] if cond else items[3]
    return eval_expr(branch, env)


def _eval_fun(items: List[Any], env: Environment) -> Function:
    # (fun (<params> ...) <body...>)：允許多個 body，回傳最後一個結果
    if len(items) < 3:
        raise SyntaxEvalError()
    params_expr = items[1]
    if not isinstance(params_expr, ListExpr):
        raise SyntaxEvalError()
    params: List[str] = []
    for p in params_expr.items:
        if not isinstance(p, Symbol):
            raise SyntaxEvalError()
        params.append(p.name)
    body = items[2:]
    return Function(params, body, env)


def _eval_and(items: List[Any], env: Environment) -> bool:
    # (and a b c ...) 逐一短路求值：遇 False 立即返回 False
    if len(items) < 3:
        raise SyntaxEvalError()
    result = True
    for expr in items[1:]:
        val = eval_expr(expr, env)
        if not isinstance(val, bool):
            raise TypeEvalError("boolean", builtins.value_type_name(val))
        result = result and val
        if not result:
            return False
    return result


def _eval_or(items: List[Any], env: Environment) -> bool:
    # (or a b [c ...])：僅比較前兩個運算元，其餘忽略（依測資規格）
    if len(items) < 3:
        raise SyntaxEvalError()
    left = eval_expr(items[1], env)
    right = eval_expr(items[2], env)
    if not isinstance(left, bool):
        raise TypeEvalError("boolean", builtins.value_type_name(left))
    if not isinstance(right, bool):
        raise TypeEvalError("boolean", builtins.value_type_name(right))
    return left or right


def _eval_not(items: List[Any], env: Environment) -> bool:
    if len(items) != 2:
        raise SyntaxEvalError()
    val = eval_expr(items[1], env)
    if not isinstance(val, bool):
        raise TypeEvalError("boolean", builtins.value_type_name(val))
    return not val

