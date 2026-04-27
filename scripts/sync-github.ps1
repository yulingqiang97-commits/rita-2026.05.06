param(
    [string]$CommitMessage
)

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

git rev-parse --is-inside-work-tree | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Current folder is not a Git repository." -ForegroundColor Red
    exit 1
}

$remoteNames = git remote
if (-not ($remoteNames -contains "origin")) {
    Write-Host "GitHub remote is not configured. Run scripts\\setup-github.cmd first." -ForegroundColor Yellow
    exit 1
}

$remote = git remote get-url origin

if (-not $CommitMessage) {
    $CommitMessage = "Rita update $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
}

git add -A
if ($LASTEXITCODE -ne 0) {
    Write-Host "git add failed." -ForegroundColor Red
    exit 1
}

$hasUnpushedCommits = $false
$currentBranch = git branch --show-current
$upstreamRef = git for-each-ref --format="%(upstream:short)" "refs/heads/$currentBranch"
if ($upstreamRef) {
    $aheadCount = git rev-list --count "$upstreamRef..HEAD"
    if ($LASTEXITCODE -eq 0 -and [int]$aheadCount -gt 0) {
        $hasUnpushedCommits = $true
    }
} else {
    $commitCount = git rev-list --count HEAD 2>$null
    if ($LASTEXITCODE -eq 0 -and [int]$commitCount -gt 0) {
        $hasUnpushedCommits = $true
    }
}

$hasChanges = git diff --cached --name-only
if (-not $hasChanges -and -not $hasUnpushedCommits) {
    Write-Host "No staged changes. Repository is already up to date." -ForegroundColor Green
    exit 0
}

git config user.name | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Git user.name is not set. Run scripts\\setup-github.cmd first." -ForegroundColor Yellow
    exit 1
}

git config user.email | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Git user.email is not set. Run scripts\\setup-github.cmd first." -ForegroundColor Yellow
    exit 1
}

if ($hasChanges) {
    git commit -m $CommitMessage
    if ($LASTEXITCODE -ne 0) {
        Write-Host "git commit failed." -ForegroundColor Red
        exit 1
    }
}

git push -u origin main
if ($LASTEXITCODE -ne 0) {
    Write-Host "git push failed. Check GitHub login, repository access, or remote URL." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Sync completed." -ForegroundColor Green
Write-Host "Remote: $remote"
