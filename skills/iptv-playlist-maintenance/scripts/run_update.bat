@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist logs mkdir logs
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1
set GCM_INTERACTIVE=never
set GIT_TERMINAL_PROMPT=0
echo [%date% %time%] ===== start local_update =====>> logs\update.log
python local_update.py >> logs\update.log 2>&1
echo [%date% %time%] ===== end local_update exit=%errorlevel% =====>> logs\update.log
exit /b %errorlevel%
