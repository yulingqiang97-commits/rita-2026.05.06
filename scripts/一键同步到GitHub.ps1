param(
    [string]$CommitMessage
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

git rev-parse --is-inside-work-tree | Out-Null

$remoteNames = git remote
if (-not ($remoteNames -contains "origin")) {
    Write-Host "GitHub remote is not configured. Run scripts\\初始化GitHub远程.cmd first." -ForegroundColor Yellow
    exit 1
}
$remote = git remote get-url origin

if (-not $CommitMessage) {
    $CommitMessage = "Rita update $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
}

git add -A

$hasChanges = git diff --cached --name-only
if (-not $hasChanges) {
    Write-Host "No staged changes. Repository is already up to date." -ForegroundColor Green
    exit 0
}

git commit -m $CommitMessage
git push -u origin main

Write-Host ""
Write-Host "Sync completed." -ForegroundColor Green
Write-Host "Remote: $remote"
