$ErrorActionPreference = "Stop"

try {
    $projectDirectory = $PSScriptRoot
    $launcher = Join-Path $projectDirectory "INICIAR_WINDOWS.bat"

    if (-not (Test-Path -LiteralPath $launcher)) {
        throw "INICIAR_WINDOWS.bat nao foi encontrado em: $projectDirectory"
    }

    $shell = New-Object -ComObject WScript.Shell
    $desktop = [Environment]::GetFolderPath([Environment+SpecialFolder]::DesktopDirectory)
    $startMenu = Join-Path $env:APPDATA "Microsoft\Windows\Start Menu\Programs"

    foreach ($destination in @($desktop, $startMenu)) {
        if (-not (Test-Path -LiteralPath $destination)) {
            New-Item -ItemType Directory -Path $destination -Force | Out-Null
        }

        $shortcutPath = Join-Path $destination "JRS Prospector 5.4.lnk"
        $shortcut = $shell.CreateShortcut($shortcutPath)
        $shortcut.TargetPath = $launcher
        $shortcut.WorkingDirectory = $projectDirectory
        $shortcut.IconLocation = "$env:SystemRoot\System32\shell32.dll,14"
        $shortcut.Description = "Abrir JRS Prospector 5.4 - Lista de Nichos"
        $shortcut.Save()

        if (-not (Test-Path -LiteralPath $shortcutPath)) {
            throw "O Windows nao confirmou a criacao de: $shortcutPath"
        }

        Write-Host "[OK] Criado: $shortcutPath" -ForegroundColor Green
    }

    Write-Host ""
    Write-Host "O atalho JRS Prospector 5.4 foi instalado com sucesso." -ForegroundColor Cyan
    exit 0
}
catch {
    Write-Host "[ERRO] $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
