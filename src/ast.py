from dataclasses import dataclass
from typing import Any, List


# 字面量節點，直接保存原始值（數字、布林等），求值時直接回傳 value
@dataclass
class Literal:
    value: Any


# 符號節點，保存識別字名稱；求值時會到環境查詢 name 對應的值
@dataclass
class Symbol:
    name: str


# 清單節點，代表一個 S-expression；items[0] 為運算子，其餘為引數
@dataclass
class ListExpr:
    items: List[Any]

