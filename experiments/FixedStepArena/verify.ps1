$ErrorActionPreference = 'Stop'
$project = Join-Path $PSScriptRoot 'FixedStepArena.csproj'
$assembly = Join-Path $PSScriptRoot 'bin/Release/net9.0/FixedStepArena.dll'

dotnet build $project --configuration Release
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }

dotnet $assembly check
if ($LASTEXITCODE -ne 0) { throw 'Arena checks failed' }

function Read-Trace([switch] $Changed) {
    $arguments = @($assembly, 'trace')
    if ($Changed) { $arguments += '--changed' }
    $trace = @(dotnet @arguments)
    if ($LASTEXITCODE -ne 0 -or $trace.Count -ne 9) {
        throw 'Trace process failed or returned the wrong number of snapshots'
    }
    for ($i = 0; $i -lt $trace.Count; $i++) {
        if ($trace[$i] -cnotmatch "^$i [A-F0-9]{64}$") {
            throw "Malformed snapshot at tick $i"
        }
    }
    return $trace
}

$baseline = @(Read-Trace)
for ($trial = 1; $trial -le 10; $trial++) {
    $replay = @(Read-Trace)
    if (($baseline -join "`n") -cne ($replay -join "`n")) {
        throw "Fresh-process replay $trial differs from baseline"
    }
}

$changed = @(Read-Trace -Changed)
$firstDifference = 0
while ($firstDifference -lt $baseline.Count -and $baseline[$firstDifference] -ceq $changed[$firstDifference]) {
    $firstDifference++
}
if ($firstDifference -ne 2) { throw "Expected changed command at tick 2, got $firstDifference" }
Write-Output 'Verified 10 fresh-process replays against the baseline. Changed command first diverges at tick 2.'
