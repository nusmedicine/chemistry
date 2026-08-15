<#
.SYNOPSIS
  Push master to GitHub, which triggers the Pages deploy, and watch it land.

.EXAMPLE
  .\scripts\deploy.ps1
  npm run deploy

  Refuses to push with uncommitted changes (commit first with
  scripts\commit.ps1). Watches the GitHub Actions run if the gh CLI is
  installed, then prints the live URL.
#>
$ErrorActionPreference = 'Continue'
Set-Location (Join-Path $PSScriptRoot '..')

$site = 'https://nusmedicine.github.io/chemistry/'
$repo = 'nusmedicine/chemistry'

if (git status --porcelain) {
  Write-Host "Uncommitted changes - commit first (scripts\commit.ps1)." -ForegroundColor Red
  git status --short
  exit 1
}

$branch = (git rev-parse --abbrev-ref HEAD).Trim()
if ($branch -ne 'master') {
  Write-Host "On branch '$branch'; the site deploys from master." -ForegroundColor Red
  exit 1
}

Write-Host "Pushing master to origin ..." -ForegroundColor Cyan
git push origin master 2>&1 | ForEach-Object { "$_" }
if ($LASTEXITCODE -ne 0) { Write-Host "Push failed." -ForegroundColor Red; exit $LASTEXITCODE }

# Watch the deploy if gh is available (PATH, or its default install location).
$gh = Get-Command gh -ErrorAction SilentlyContinue
if (-not $gh -and (Test-Path "$env:ProgramFiles\GitHub CLI\gh.exe")) { $gh = "$env:ProgramFiles\GitHub CLI\gh.exe" } elseif ($gh) { $gh = $gh.Source }

if ($gh) {
  Start-Sleep -Seconds 8
  $runId = & $gh run list --repo $repo --workflow 'Deploy book' --limit 1 --json databaseId --jq '.[0].databaseId'
  if ($runId) {
    Write-Host "Watching deploy run $runId ..." -ForegroundColor Cyan
    & $gh run watch $runId --repo $repo --exit-status
    if ($LASTEXITCODE -eq 0) {
      Write-Host "Deployed: $site" -ForegroundColor Green
    } else {
      Write-Host "Deploy run failed - see: https://github.com/$repo/actions" -ForegroundColor Red
      exit 1
    }
  }
} else {
  Write-Host "Pushed. Deploy runs on GitHub Actions (about two minutes): https://github.com/$repo/actions" -ForegroundColor Green
  Write-Host "Site: $site"
}
