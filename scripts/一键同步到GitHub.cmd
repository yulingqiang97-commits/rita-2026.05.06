@echo off
set /p COMMIT_MSG=请输入本次更新说明(可直接回车用默认说明): 
if "%COMMIT_MSG%"=="" (
    powershell -ExecutionPolicy Bypass -File "%~dp0sync-github.ps1"
) else (
    powershell -ExecutionPolicy Bypass -File "%~dp0sync-github.ps1" -CommitMessage "%COMMIT_MSG%"
)
pause
