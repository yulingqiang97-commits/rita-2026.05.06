@echo off
set /p REPO_URL=请输入 GitHub 仓库地址(例如 https://github.com/你的用户名/Rita.git): 
set /p GIT_NAME=请输入 Git 用户名(可直接回车跳过): 
set /p GIT_EMAIL=请输入 Git 邮箱(可直接回车跳过): 
powershell -ExecutionPolicy Bypass -File "%~dp0setup-github.ps1" -RepoUrl "%REPO_URL%" -GitUserName "%GIT_NAME%" -GitUserEmail "%GIT_EMAIL%"
pause
