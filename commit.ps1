# Datetime branch workflow: create branch -> commit -> push
# Branch format: yyyy/MM/dd-HH：mm (full-width colon for Windows Git)
# Usage: .\commit.ps1 "commit message"

param(
    [string]$Message = ""
)

Set-Location $PSScriptRoot

$colon = [char]0xFF1A
$dt = Get-Date
$branch = "{0}/{1:00}/{2:00}-{3:00}{4}{5:00}" -f $dt.Year, $dt.Month, $dt.Day, $dt.Hour, $colon, $dt.Minute

if (-not $Message) {
    $Message = "Update at $branch"
}

if (-not (git status --porcelain)) {
    Write-Error "No changes to commit."
    exit 1
}

git checkout -b $branch
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

git add .
git commit -m $Message
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

git push -u origin HEAD
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Pushed to branch: $branch"
