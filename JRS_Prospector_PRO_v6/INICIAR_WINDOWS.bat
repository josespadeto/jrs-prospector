@echo off
setlocal
cd /d "%~dp0"
title JRS Prospector v5.4 - Lista de Nichos

set "PY_CMD="
where py >nul 2>nul
if not errorlevel 1 set "PY_CMD=py -3"
if defined PY_CMD goto :RUN
where python >nul 2>nul
if not errorlevel 1 set "PY_CMD=python"
if not defined PY_CMD goto :NO_PYTHON

:RUN
%PY_CMD% bootstrap.py
set "RC=%ERRORLEVEL%"

if "%RC%"=="0" goto :END

echo.
echo ============================================
echo JRS Prospector encontrou um erro.
echo Codigo de saida: %RC%
echo ============================================
echo.
echo Consulte:
echo   jrs_bootstrap.log
echo   jrs_server.log
echo.
echo Esta janela ficara aberta para diagnostico.
echo Digite EXIT e pressione ENTER quando quiser fechar.
echo.
cmd /k
goto :END

:NO_PYTHON
echo.
echo [ERRO] Python nao foi encontrado no PATH.
echo.
echo Instale o Python 3 marcando a opcao "Add Python to PATH".
echo Endereco oficial: https://www.python.org/downloads/windows/
echo Esta janela ficara aberta.
cmd /k

:END
endlocal
