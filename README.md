# Mini-LISP 直譯器

一個使用 Python 實作的 Mini-LISP 直譯器，支援基本 LISP 語法、函式定義、閉包、遞迴等功能。本專案採用經典的三階段編譯器架構：詞法分析 (Tokenization) → 語法分析 (Parsing) → 求值 (Evaluation)。

## 專案簡介

本專案實作了一個功能完整的 Mini-LISP 直譯器，能夠執行 LISP 程式並正確處理各種語法結構與錯誤。專案架構清晰，程式碼易於理解與擴展。

### 主要特色

- ✅ **完整的 LISP 語法支援**：支援數值運算、邏輯運算、條件判斷、函式定義等
- ✅ **閉包與遞迴**：完整支援函式閉包與遞迴呼叫
- ✅ **錯誤處理**：詳細的語法錯誤與型別錯誤提示
- ✅ **測試完整**：包含 24 個公開測試案例
- ✅ **程式碼品質**：清晰的模組化設計與完整的程式碼文件

## 系統需求

- Python 3.7 或以上版本
- PowerShell (Windows) 用於執行測試腳本

## 安裝與執行

### 1. 複製專案

```bash
git clone <repository-url>
cd compiler_final_project
```

### 2. 執行 Mini-LISP 程式

#### 從檔案執行

```bash
python main.py <filename.lsp>
```

例如：
```bash
python main.py public_test_data/05_1.lsp
```

#### 從標準輸入執行

```bash
python main.py
```
然後輸入 LISP 程式碼，按 Ctrl+D (Linux/Mac) 或 Ctrl+Z (Windows) 結束輸入。

或使用管道：
```bash
echo "(print-num (+ 1 2))" | python main.py
```

## 專案結構

```
compiler_final_project/
├── main.py                    # 主程式進入點
├── src/                       # 原始碼目錄
│   ├── tokenizer.py           # 詞法分析器：將原始碼切割成 tokens
│   ├── parser.py              # 語法分析器：將 tokens 轉換為 AST
│   ├── ast.py                 # 抽象語法樹節點定義
│   ├── evaluator.py           # 求值器：執行 AST
│   ├── builtins.py            # 內建函式實作
│   └── errors.py              # 錯誤類別定義
├── public_test_data/          # 測試資料目錄
│   ├── 01_1.lsp, 01_1.ans    # 測試案例與答案
│   └── ...                    # 更多測試案例
├── run_all_tests.ps1          # PowerShell 測試腳本
├── 程式碼說明文件.md          # 詳細程式碼說明
└── README.md                  # 本文件
```

## 執行測試

### 執行所有測試

使用 PowerShell 執行：

```powershell
.\run_all_tests.ps1
```

### 執行單一測試

```bash
python main.py public_test_data/01_1.lsp
```

然後比對輸出與對應的 `.ans` 檔案。

## 支援的語法特性

### 1. 基本資料型別
- **數字**：整數 (例如：`42`, `-10`)
- **布林值**：`#t` (true), `#f` (false)

### 2. 內建運算子

#### 算術運算
- `(+ a b ...)` - 加法
- `(- a b)` - 減法
- `(* a b ...)` - 乘法
- `(/ a b)` - 除法
- `(mod a b)` - 取餘數

#### 比較運算
- `(> a b)` - 大於
- `(< a b)` - 小於
- `(= a b)` - 等於

#### 邏輯運算
- `(and a b ...)` - 邏輯 AND
- `(or a b ...)` - 邏輯 OR
- `(not a)` - 邏輯 NOT

### 3. 控制結構
- `(if condition then-expr else-expr)` - 條件判斷

### 4. 函式定義與呼叫
- `(define var-name value)` - 定義變數
- `(fun (param...) body...)` - 定義匿名函式
- `(define func-name (fun (param...) body...))` - 定義具名函式

### 5. 輸出
- `(print-num n)` - 輸出數字
- `(print-bool b)` - 輸出布林值

## 程式範例

### 範例 1：基本運算

```lisp
(print-num (+ 1 2 3))
; 輸出：6

(print-bool (> 5 3))
; 輸出：#t
```

### 範例 2：條件判斷

```lisp
(print-num (if #t 1 2))
; 輸出：1

(print-num (if #f 1 2))
; 輸出：2
```

### 範例 3：函式定義與呼叫

```lisp
(define square 
  (fun (x) (* x x)))

(print-num (square 5))
; 輸出：25
```

### 範例 4：遞迴函式 (階乘)

```lisp
(define factorial
  (fun (n)
    (if (= n 0)
        1
        (* n (factorial (- n 1))))))

(print-num (factorial 5))
; 輸出：120
```

### 範例 5：閉包

```lisp
(define make-adder
  (fun (x)
    (fun (y) (+ x y))))

(define add5 (make-adder 5))
(print-num (add5 3))
; 輸出：8
```

## 錯誤處理

直譯器會偵測並報告以下錯誤：

- **syntax error** - 語法錯誤（括號不匹配、非法語法等）
- **Type Error** - 型別錯誤（對非數字進行算術運算等）
- **Unbound variable** - 使用未定義的變數
- **Attempt to apply non-function** - 嘗試呼叫非函式物件

## 架構說明

專案採用經典的直譯器三階段架構：

```
原始碼 (source code)
    ↓
詞法分析 (tokenizer.py)
    ↓
Token 串列
    ↓
語法分析 (parser.py)
    ↓
抽象語法樹 AST (ast.py)
    ↓
求值執行 (evaluator.py + builtins.py)
    ↓
結果輸出
```

### 核心模組職責

- **tokenizer.py**：將原始碼字串切割成 token 序列
- **parser.py**：將 token 序列轉換為抽象語法樹 (AST)
- **ast.py**：定義 AST 節點類型 (Literal, Symbol, ListExpr)
- **evaluator.py**：遞迴求值 AST 並維護執行環境
- **builtins.py**：實作所有內建函式與運算子
- **errors.py**：定義各種錯誤類別

詳細的程式碼說明請參考 [程式碼說明文件.md](程式碼說明文件.md)。

## 開發資訊

- **程式語言**：Python 3.7+
- **開發環境**：Windows PowerShell
- **測試案例**：24 個公開測試案例 (01_1 ~ 08_2, b1_1 ~ b4_2)
