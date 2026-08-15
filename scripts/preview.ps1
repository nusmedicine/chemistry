<#
.SYNOPSIS
  Full production build (widgets -> myst -> widget injection), then serve it
  locally and open the browser.

.EXAMPLE
  .\scripts\preview.ps1            # build, serve http://localhost:8123/
  .\scripts\preview.ps1 -Subpath   # build as GitHub Pages does (BASE_URL=/chemistry)
                                   # and serve http://localhost:8123/chemistry/
  .\scripts\preview.ps1 -NoBuild   # just serve the last build
  npm run preview

  Widgets only load in this production preview, never under `myst start`.
  Ctrl-C stops the server. Check the console of a fresh browser tab: zero
  errors is the bar (React #418 means the widget pipeline regressed).
#>
param(
  [switch] $Subpath,
  [switch] $NoBuild,
  [int] $Port = 8123
)

$ErrorActionPreference = 'Continue'
$root = Resolve-Path (Join-Path $PSScriptRoot '..')
Set-Location $root

if (-not $NoBuild) {
  if ($Subpath) { $env:BASE_URL = '/chemistry' } else { Remove-Item Env:BASE_URL -ErrorAction SilentlyContinue }
  Write-Host ("Building" + $(if ($Subpath) { " with BASE_URL=/chemistry" } else { "" }) + " ...") -ForegroundColor Cyan
  npm run build
  if ($LASTEXITCODE -ne 0) { Write-Host "Build failed." -ForegroundColor Red; exit $LASTEXITCODE }
  Remove-Item Env:BASE_URL -ErrorAction SilentlyContinue
}

if (-not (Test-Path (Join-Path $root '_build\html\index.html'))) {
  Write-Host "No build output at _build\html - run without -NoBuild." -ForegroundColor Red
  exit 1
}

if ($Subpath) {
  # Serve a folder whose 'chemistry' entry is a junction to the build, so the
  # site answers at /chemistry/ exactly as on GitHub Pages.
  # _build is itself a junction on this machine (Dropbox), so link to the
  # physical build directory. The link lives under %TEMP%: junctions created
  # directly under %LOCALAPPDATA%\book-chem* did not resolve here (Node and
  # cmd both saw ENOENT through them), while %TEMP% works. Created with
  # mklink and removed with rmdir, which never recurses into the target.
  $buildItem = Get-Item (Join-Path $root '_build')
  $buildDir = if ($buildItem.LinkType -eq 'Junction') { [string]$buildItem.Target } else { $buildItem.FullName }
  $htmlDir = Join-Path $buildDir 'html'
  $serveDir = Join-Path $env:TEMP 'book-chem-subpath'
  New-Item -ItemType Directory -Force $serveDir | Out-Null
  $link = Join-Path $serveDir 'chemistry'
  if (Test-Path $link) { cmd /c rmdir "$link" }
  cmd /c mklink /J "$link" "$htmlDir" | Out-Null
  if (-not (Test-Path (Join-Path $link 'index.html'))) {
    Write-Host "Could not link $link to $htmlDir." -ForegroundColor Red
    exit 1
  }
  $url = "http://localhost:$Port/chemistry/"
} else {
  $serveDir = Join-Path $root '_build\html'
  $url = "http://localhost:$Port/"
}

Write-Host "Serving $url  (Ctrl-C to stop)" -ForegroundColor Green
Start-Process $url
npx http-server $serveDir -p $Port -c-1
