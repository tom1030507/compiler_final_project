Param(
    [string]$PythonExe = "python",
    [string]$MainPath = "main.py",
    [string]$DataDir = "public_test_data"
)

function Normalize($text) {
    if ($null -eq $text) { return "" }
    return ($text -replace "`r", "") -replace "`n+$", ""
}

function Run-Test($file) {
    $inputPath = Join-Path $DataDir $file
    $ansPath = [IO.Path]::ChangeExtension($inputPath, ".ans")

    Write-Host "=== Running $file ==="
    $outputLines = & $PythonExe $MainPath $inputPath
    $exitCode = $LASTEXITCODE
    $actual = ($outputLines -join "`n")
    $expected = ""
    if (Test-Path $ansPath) {
        $expected = Get-Content -Raw $ansPath
    } else {
        Write-Host ">>> Missing ans file: $ansPath" -ForegroundColor Yellow
    }

    $aNorm = Normalize($actual)
    $eNorm = Normalize($expected)

    if ($exitCode -ne 0) {
        Write-Host ">>> Exit code $exitCode" -ForegroundColor Red
    }

    if ($aNorm -eq $eNorm) {
        Write-Host "PASS" -ForegroundColor Green
    } else {
        Write-Host "FAIL" -ForegroundColor Red
        Write-Host "--- expected ---"
        Write-Host $expected
        Write-Host "--- actual ---"
        Write-Host $actual
    }

    Write-Host ""
}

$tests = @(
    "01_1.lsp", "01_2.lsp",
    "02_1.lsp", "02_2.lsp",
    "03_1.lsp", "03_2.lsp",
    "04_1.lsp", "04_2.lsp",
    "05_1.lsp", "05_2.lsp",
    "06_1.lsp", "06_2.lsp",
    "07_1.lsp", "07_2.lsp",
    "08_1.lsp", "08_2.lsp",
    "b1_1.lsp", "b1_2.lsp",
    "b2_1.lsp", "b2_2.lsp",
    "b3_1.lsp", "b3_2.lsp",
    "b4_1.lsp", "b4_2.lsp"
)

foreach ($t in $tests) {
    Run-Test $t
}

Write-Host "All tests finished."

