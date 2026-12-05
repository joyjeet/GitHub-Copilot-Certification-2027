<#
.SYNOPSIS
Run the Trailhead Gear Rentals test suites (Python and .NET) and report one result per suite.

.DESCRIPTION
PowerShell equivalent of scripts/run-tests.sh. The script only reads the repository and runs tests.
It deletes nothing and needs no network access.
Exit status: 0 every selected suite passed, 1 a suite failed.
Set the PYTHON environment variable to choose the Python interpreter (default: python).

.EXAMPLE
./scripts/run-tests.ps1
.EXAMPLE
./scripts/run-tests.ps1 -PythonOnly
#>
[CmdletBinding()]
param(
    [switch]$PythonOnly,
    [switch]$DotnetOnly
)

if ($PythonOnly -and $DotnetOnly) {
    Write-Error "Use -PythonOnly or -DotnetOnly, not both."
    exit 2
}

# Find the repository root: the nearest parent folder of this script that contains src/python.
$root = $PSScriptRoot
while ($root -and -not (Test-Path (Join-Path $root "src/python"))) {
    $root = Split-Path $root -Parent
}
if (-not $root) {
    Write-Error "Cannot find src/python above $PSScriptRoot"
    exit 2
}

$python = if ($env:PYTHON) { $env:PYTHON } else { "python" }
$status = 0

if (-not $DotnetOnly) {
    Push-Location (Join-Path $root "src/python")
    & $python -m pytest -q
    $ok = ($LASTEXITCODE -eq 0)
    Pop-Location
    if ($ok) { Write-Output "Python tests: PASS" } else { Write-Output "Python tests: FAIL"; $status = 1 }
}
if (-not $PythonOnly) {
    Push-Location (Join-Path $root "src/dotnet")
    & dotnet test
    $ok = ($LASTEXITCODE -eq 0)
    Pop-Location
    if ($ok) { Write-Output ".NET tests: PASS" } else { Write-Output ".NET tests: FAIL"; $status = 1 }
}
exit $status
