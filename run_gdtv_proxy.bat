@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist "logs" mkdir "logs"
node gdtv_proxy.mjs >> "logs\gdtv_proxy.log" 2>&1
