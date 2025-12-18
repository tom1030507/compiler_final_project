from typing import List, Callable, Any
from src.errors import SyntaxEvalError, TypeEvalError


def value_type_name(val: Any) -> str:
    if isinstance(val, bool):
        return "boolean"
    if isinstance(val, int):
        return "number"
    if callable(val):
        return "function"
    return "unknown"


def require_args(name: str, args: List[Any], *, min_args: int = None, exact: int = None):
    # 檢查參數數量是否符合要求
    # exact：需精確符合；min_args：需至少多少個（可同時 None）
    if exact is not None and len(args) != exact:
        raise SyntaxEvalError()
    if min_args is not None and len(args) < min_args:
        raise SyntaxEvalError()


def ensure_numbers(args: List[Any]):
    # 驗證所有引數為整數（布林不視為數字，避免 True/False 被當 1/0）
    for a in args:
        if isinstance(a, bool):
            raise TypeEvalError("number", "boolean")
        if not isinstance(a, int):
            raise TypeEvalError("number", value_type_name(a))


def ensure_booleans(args: List[Any]):
    # 驗證所有引數為布林值
    for a in args:
        if not isinstance(a, bool):
            raise TypeEvalError("boolean", value_type_name(a))


def add(args: List[Any]) -> int:
    # 數字相加
    require_args("+", args, min_args=2)
    ensure_numbers(args)
    return sum(args)


def sub(args: List[Any]) -> int:
    # 雙運算元相減：a0 - a1
    require_args("-", args, exact=2)
    ensure_numbers(args)
    return args[0] - args[1]


def mul(args: List[Any]) -> int:
    # 連乘
    require_args("*", args, min_args=2)
    ensure_numbers(args)
    result = 1
    for a in args:
        result *= a
    return result


def div(args: List[Any]) -> int:
    # 兩運算元整數除法，遇 0 丟 SyntaxEvalError；結果截斷
    require_args("/", args, exact=2)
    ensure_numbers(args)
    if args[1] == 0:
        raise SyntaxEvalError()
    return int(args[0] / args[1])


def mod(args: List[Any]) -> int:
    # 取餘數（a0 % a1），除數為 0 時丟 SyntaxEvalError
    require_args("mod", args, exact=2)
    ensure_numbers(args)
    if args[1] == 0:
        raise SyntaxEvalError()
    return args[0] % args[1]


def greater(args: List[Any]) -> bool:
    # 雙運算元大於判斷：a0 > a1
    require_args(">", args, exact=2)
    ensure_numbers(args)
    return args[0] > args[1]


def less(args: List[Any]) -> bool:
    # 雙運算元小於判斷：a0 < a1
    require_args("<", args, exact=2)
    ensure_numbers(args)
    return args[0] < args[1]


def equal(args: List[Any]) -> bool:
    # 全部等於首個值：a1..n 都要等於 a0
    require_args("=", args, min_args=2)
    ensure_numbers(args)
    return all(args[i] == args[0] for i in range(1, len(args)))


def print_num(args: List[Any]) -> None:
    # 印出數字，回傳 None 作為副作用函式
    require_args("print-num", args, exact=1)
    ensure_numbers(args)
    print(args[0])
    return None


def print_bool(args: List[Any]) -> None:
    # 以 #t/#f 形式印出布林，回傳 None 作為副作用函式
    require_args("print-bool", args, exact=1)
    ensure_booleans(args)
    print("#t" if args[0] else "#f")
    return None


BUILTIN_TABLE: dict[str, Callable[[List[Any]], Any]] = {
    "+": add,
    "-": sub,
    "*": mul,
    "/": div,
    "mod": mod,
    ">": greater,
    "<": less,
    "=": equal,
    "print-num": print_num,
    "print-bool": print_bool,
}

