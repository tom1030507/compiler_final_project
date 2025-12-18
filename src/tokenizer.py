import re
from typing import List


class TokenizeError(Exception):
    pass


# 遇到這些字元就視為 token 分隔
# ATOM_BREAK 之外的連續字元會被視為一個 atom
ATOM_BREAK = set(["(", ")", " ", "\t", "\r", "\n"])


def tokenize(source: str) -> List[str]:
    """
    Convert source string into flat list of tokens.
    範例：
      "(+ 1 2)" -> ["(", "+", "1", "2", ")"]
    不做型別判斷，僅負責純字串切分。
    """
    tokens: List[str] = []
    i = 0
    length = len(source)
    while i < length:
        ch = source[i]
        if ch in (" ", "\t", "\r", "\n"):
            i += 1
            continue
        if ch in ("(", ")"):
            tokens.append(ch)
            i += 1
            continue
        # read atom：讀取一個非分隔字串
        start = i
        # 持續向後尋找，直到碰到分隔符號；[start, i) 即一個 atom
        while i < length and source[i] not in ATOM_BREAK:
            i += 1
        atom = source[start:i]
        if atom == "":
            continue
        tokens.append(atom)
    return tokens

