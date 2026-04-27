param(
    [Parameter(Mandatory = $true)]
    [string]$RepoUrl,
    [string]$GitUserName,
    [string]$GitUserEmail
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

git rev-parse --is-inside-work-tree | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Current folder is not a Git repository." -ForegroundColor Red
    exit 1
}

if ($GitUserName) {
    git config user.name $GitUserName
}

if ($GitUserEmail) {
    git config user.email $GitUserEmail
}

$currentBranch = git branch --show-current
if (-not $currentBranch) {
    git checkout -b main | Out-Null
} elseif ($currentBranch -ne "main") {
    git branch -M main
}

$remoteNames = git remote
if ($remoteNames -contains "origin") {
    git remote set-url origin $RepoUrl
} else {
    git remote add origin $RepoUrl
}

Write-Host ""
Write-Host "GitHub remote configured." -ForegroundColor Green
Write-Host "Repository: $repoRoot"
Write-Host "Remote: $RepoUrl"
if (-not $GitUserName -or -not $GitUserEmail) {
    Write-Host "Tip: set both Git user name and email before first sync." -ForegroundColor Yellow
}
Write-Host ""
Write-Host "Next steps:"
Write-Host "1. Run scripts\\sync-github.cmd"
Write-Host "2. Complete GitHub sign-in on the first push"
