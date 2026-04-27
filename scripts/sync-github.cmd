@echo off
echo Running Rita GitHub sync...
powershell -ExecutionPolicy Bypass -File "%~dp0sync-github.ps1"
pause
