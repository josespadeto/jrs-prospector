@echo off
setlocal
cd /d "%~dp0"
title Reparar JRS Prospector 5.4

echo ============================================
echo JRS Prospector 5.4 - Reparacao do Windows
echo ============================================
echo.
echo Este procedimento recria apenas o ambiente Python local.
echo Sua chave e suas configuracoes serao preservadas.
echo.
choice /C SN /M "Deseja continuar"
if errorlevel 2 goto :END

if exist ".venv" rmdir /s /q ".venv"
if exist "jrs_bootstrap.log" del /q "jrs_bootstrap.log"
if exist "jrs_server.log" del /q "jrs_server.log"

echo.
echo Reparacao preparada. Iniciando o JRS...
call "INICIAR_WINDOWS.bat"

:END
endlocal
