@echo off
cd /d "%~dp0"
start "" /b python web\server.py
timeout /t 2 /nobreak >nul
start "" http://127.0.0.1:8504
echo Web Evidence demo is running. Close this window to stop it.
pause
