@echo off
setlocal
title Criar atalho do JRS Prospector 5.4
for %%I in ("%~dp0.") do set "JRS_DIR=%%~fI"
cd /d "%JRS_DIR%" 2>nul

echo.
echo Pasta do programa: %JRS_DIR%
echo.

if not exist "%JRS_DIR%\INICIAR_WINDOWS.bat" goto :SEM_INICIAR

echo Criando atalhos (Area de Trabalho e menu Iniciar)...
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -Command "try { $d=$env:JRS_DIR; $t=Join-Path $d 'INICIAR_WINDOWS.bat'; $w=New-Object -ComObject WScript.Shell; $dests=@([Environment]::GetFolderPath('Desktop'), (Join-Path $env:APPDATA 'Microsoft\Windows\Start Menu\Programs')); foreach($x in $dests){ if(-not (Test-Path -LiteralPath $x)){ New-Item -ItemType Directory -Path $x -Force | Out-Null }; $p=Join-Path $x 'JRS Prospector 5.4.lnk'; $l=$w.CreateShortcut($p); $l.TargetPath=$t; $l.WorkingDirectory=$d; $l.IconLocation=($env:SystemRoot+'\System32\shell32.dll,14'); $l.Description='Abrir JRS Prospector 5.4'; $l.Save(); if(-not (Test-Path -LiteralPath $p)){ throw ('Nao foi possivel criar: '+$p) }; Write-Host ('[OK] '+$p) } } catch { Write-Host ('[ERRO] '+$_.Exception.Message); exit 1 }"
set "RC=%ERRORLEVEL%"
if not "%RC%"=="0" goto :ERRO

echo.
echo Pronto. Procure "JRS Prospector 5.4" na Area de Trabalho e no menu Iniciar.
echo.
pause
exit /b 0

:SEM_INICIAR
echo [ERRO] O arquivo INICIAR_WINDOWS.bat nao esta nesta pasta.
echo Coloque este arquivo na mesma pasta do INICIAR_WINDOWS.bat.
echo.
echo Arquivos .bat encontrados aqui:
dir /b "%JRS_DIR%\*.bat"
echo.
pause
exit /b 2

:ERRO
echo.
echo [ERRO] Nao foi possivel criar o atalho (codigo %RC%).
echo Alternativa manual: clique com o botao direito em INICIAR_WINDOWS.bat,
echo escolha Enviar para ^> Area de trabalho (criar atalho).
echo.
pause
exit /b %RC%
