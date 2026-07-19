# setup.ps1 - Full dev environment setup for plex-to-letterboxd
# Run from the repo root: .\scripts\setup.ps1

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# Suppress noisy profile errors (e.g. missing posh-git) that can cause early exit
$Error.Clear()

Write-Host "`n==> Checking for Python..." -ForegroundColor Cyan

$pythonCmd = $null
if (Get-Command python -ErrorAction SilentlyContinue) {
    $version = python --version 2>&1
    if ($version -match "Python 3\.(\d+)") {
        $minor = [int]$Matches[1]
        if ($minor -ge 11) {
            $pythonCmd = "python"
        }
    }
}
if (-not $pythonCmd -and (Get-Command python3 -ErrorAction SilentlyContinue)) {
    $version = python3 --version 2>&1
    if ($version -match "Python 3\.(\d+)") {
        $minor = [int]$Matches[1]
        if ($minor -ge 11) {
            $pythonCmd = "python3"
        }
    }
}
if (-not $pythonCmd) {
    Write-Host "ERROR: Python 3.11+ is required but was not found. Please install it from https://www.python.org/downloads/" -ForegroundColor Red
    exit 1
}
Write-Host "    Found: $(&$pythonCmd --version)" -ForegroundColor Green

Write-Host "`n==> Creating virtual environment..." -ForegroundColor Cyan
if (Test-Path ".venv") {
    Write-Host "    .venv already exists, skipping." -ForegroundColor Yellow
} else {
    & $pythonCmd -m venv .venv
    Write-Host "    Created .venv" -ForegroundColor Green
}

Write-Host "`n==> Activating virtual environment..." -ForegroundColor Cyan
. .\.venv\Scripts\Activate.ps1

Write-Host "`n==> Installing dev dependencies..." -ForegroundColor Cyan
pip install -r requirements-dev.txt --quiet
Write-Host "    Done." -ForegroundColor Green

Write-Host "`n==> Installing pre-commit hooks..." -ForegroundColor Cyan
pre-commit install --install-hooks
Write-Host "    Hooks installed. Commits will run pre-commit checks automatically." -ForegroundColor Green
Write-Host "    (Use git commit --no-verify to bypass if absolutely necessary.)" -ForegroundColor Yellow

Write-Host "`n==> Setup complete. Activate your environment with:" -ForegroundColor Cyan
Write-Host "    .\.venv\Scripts\activate" -ForegroundColor White
