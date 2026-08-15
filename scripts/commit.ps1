<#
.SYNOPSIS
  Stage everything and commit with a message.

.EXAMPLE
  .\scripts\commit.ps1 "Tighten the buffers worked example"
  npm run commit -- "Tighten the buffers worked example"

  With no message you are prompted for one. Nothing is pushed; use
  scripts\deploy.ps1 for that.
#>
param(
  [Parameter(Position = 0, ValueFromRemainingArguments = $true)]
  [string[]] $Message
)

$ErrorActionPreference = 'Continue'
Set-Location (Join-Path $PSScriptRoot '..')

$status = git status --porcelain
if (-not $status) {
  Write-Host "Nothing to commit - working tree is clean." -ForegroundColor Yellow
  exit 0
}

Write-Host "Changes to be committed:" -ForegroundColor Cyan
git status --short

$msg = ($Message -join ' ').Trim()
if (-not $msg) {
  $msg = Read-Host "Commit message (imperative mood, e.g. 'Add worked example to buffers chapter')"
}
if (-not $msg) {
  Write-Host "No message given; nothing committed." -ForegroundColor Yellow
  exit 1
}

git add -A 2>&1 | ForEach-Object { "$_" }
git commit -m $msg 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host ""
git log --oneline -1
Write-Host "Committed. Preview with scripts\preview.ps1, publish with scripts\deploy.ps1." -ForegroundColor Green
