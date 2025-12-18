class LispError(Exception):
    # 所有直譯器的基底錯誤，其他錯誤型別繼承自此
    pass


class SyntaxEvalError(LispError):
    # 語法或運算規則錯誤：如括號不匹配、參數數量錯、除以零等
    def __init__(self, message: str = "syntax error"):
        super().__init__(message)


class TypeEvalError(LispError):
    # 型別不符合預期：記錄期望與實際型別名
    def __init__(self, expected: str, got: str):
        super().__init__("Type error!")
        self.expected = expected
        self.got = got

