import sys
from src.tokenizer import tokenize
from src.parser import parse, ParseError
from src.evaluator import eval_program, initial_env
from src.errors import LispError, SyntaxEvalError, TypeEvalError


# 執行單一原始碼字串：負責從字串到求值的完整流程
# 1) tokenize：把程式碼切成 token 串
# 2) parse：將 token 串轉為 AST（S-expression）
# 3) initial_env：建立初始環境（目前僅空環境，內建函式由 evaluator 查表）
# 4) eval_program：逐條求值，期間的錯誤統一在此捕捉
def run_source(source: str):
    try:
        # 詞彙切分 → 產生 AST → 建立初始環境 → 逐句求值
        tokens = tokenize(source)
        exprs = parse(tokens)
        env = initial_env()
        eval_program(exprs, env)
    except ParseError:
        print("syntax error")
    except SyntaxEvalError as e:
        print(e)
    except TypeEvalError as e:
        print(e)
    except LispError as e:
        print(e)


def main():
    if len(sys.argv) < 2:
        source = sys.stdin.read()
    else:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            source = f.read()
    # 從檔案或 stdin 讀取程式內容後交給執行流程
    run_source(source)


if __name__ == "__main__":
    main()

