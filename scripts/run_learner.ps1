$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"

$LogDir = Join-Path $ProjectRoot "logs\learner_sessions"
$LearnerLog = Join-Path $LogDir "learner_$Timestamp.log"

New-Item -ItemType Directory -Path $LogDir -Force | Out-Null

$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

Write-Host "[Learner] Log: $LearnerLog"

Push-Location $ProjectRoot

try {
    $ErrorActionPreference = "Continue"

    python -X utf8 -u scripts/train_impala.py 2>&1 |
        ForEach-Object { $_.ToString() } |
        Tee-Object -FilePath $LearnerLog

    $ExitCode = $LASTEXITCODE
    $ErrorActionPreference = "Stop"

    if ($ExitCode -ne 0) {
        throw "Learner exited with code $ExitCode"
    }
}
finally {
    $ErrorActionPreference = "Stop"
    Pop-Location
    Write-Host "[Learner] Log saved: $LearnerLog"
}