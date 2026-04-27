@echo off
set /p COMMIT_MSG=Enter commit message (optional): 
if "%COMMIT_MSG%"=="" (
    powershell -ExecutionPolicy Bypass -File "%~dp0sync-github.ps1"
) else (
    powershell -ExecutionPolicy Bypass -File "%~dp0sync-github.ps1" -CommitMessage "%COMMIT_MSG%"
)
pause
