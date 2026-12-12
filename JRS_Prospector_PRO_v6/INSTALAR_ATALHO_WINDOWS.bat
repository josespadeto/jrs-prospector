@echo off
setlocal
cd /d "%~dp0"
title Instalar atalho do JRS Prospector 5.4

echo.
echo Criando o atalho JRS Prospector 5.4...
echo.

powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0criar_atalho_windows.ps1"
set "RC=%ERRORLEVEL%"

if not "%RC%"=="0" goto :ERRO
echo.
echo [OK] Atalho criado.
echo Verifique a Area de Trabalho e o menu Iniciar.
echo.
pause
exit /b 0

:ERRO
echo.
echo [ERRO] A criacao do atalho falhou. Codigo: %RC%
echo Tire uma foto desta janela para verificarmos a mensagem.
echo.
pause
exit /b %RC%
