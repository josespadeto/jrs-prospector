$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "JRS Prospector v5.4 - Lista de Nichos" -ForegroundColor Cyan

try {
    if (Get-Command py -ErrorAction SilentlyContinue) {
        & py -3 "$PSScriptRoot\bootstrap.py"
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        & python "$PSScriptRoot\bootstrap.py"
    } else {
        throw "Python 3 não encontrado. Instale em https://www.python.org/downloads/windows/ marcando Add Python to PATH."
    }
    $rc = $LASTEXITCODE
    if ($rc -ne 0) {
        Write-Host ""
        Write-Host "Falha ao iniciar. Consulte jrs_bootstrap.log e jrs_server.log." -ForegroundColor Red
        Read-Host "Pressione ENTER para manter o diagnóstico visível"
        exit $rc
    }
} catch {
    Write-Host $_ -ForegroundColor Red
    Read-Host "Pressione ENTER para fechar"
    exit 1
}
