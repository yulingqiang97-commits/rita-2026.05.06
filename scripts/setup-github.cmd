@echo off
set /p REPO_URL=Enter GitHub repo URL (example https://github.com/yourname/Rita.git): 
set /p GIT_NAME=Enter Git user name (optional): 
set /p GIT_EMAIL=Enter Git email (optional): 
powershell -ExecutionPolicy Bypass -File "%~dp0setup-github.ps1" -RepoUrl "%REPO_URL%" -GitUserName "%GIT_NAME%" -GitUserEmail "%GIT_EMAIL%"
pause
