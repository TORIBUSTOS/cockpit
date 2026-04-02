@echo off
setlocal

echo.
echo  TORO COCKPIT — Iniciando...
echo.

:: Matar procesos específicos en los puertos 5160 (Vite) y 5161 (Backend)
echo  Liberando puertos 5160 y 5161 (si están ocupados)...
for /f "tokens=5" %%a in ('netstat -aon ^| findstr LISTENING ^| findstr :5160') do taskkill /f /t /pid %%a 2>nul
for /f "tokens=5" %%a in ('netstat -aon ^| findstr LISTENING ^| findstr :5161') do taskkill /f /t /pid %%a 2>nul

echo.
start "TORO Cockpit" /d "%~dp0src" cmd /k npm run dev:all
timeout /t 4 /nobreak >nul
start chrome http://localhost:5160
