param(
    [ValidateRange(1, 10000)]
    [int]$Episodes = 10,

    [ValidateRange(1, 4)]
    [int]$Level = 1,

    [switch]$ShowLog
)

$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot

$UEExe = "C:\Program Files\Epic Games\UE_5.6\Engine\Binaries\Win64\UnrealEditor.exe"
$UEProject = "D:\school_pro_test\specialtopic 5.6\specialtopic.uproject"
$BotMaps = @{
    1 = "ez_aiplayer"
    2 = "mid_aiplayer"
    3 = "move_aiplayer"
    4 = "mix_aiplayer"
}

$MapName = $BotMaps[$Level]
$UEMap = "/Game/ThirdPerson/Maps/$MapName"

$FramePort = 9999
$ActionPort = 12345
$EventPort = 12346

$Timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$LogDir = Join-Path $ProjectRoot `
    "logs\bot_sessions\level${Level}_${Episodes}ep_$Timestamp"

New-Item -ItemType Directory -Path $LogDir -Force | Out-Null

$ActorLog = Join-Path $LogDir "actor.log"
$ErrorLog = Join-Path $LogDir "actor_error.log"

$PythonExe = (Get-Command python).Source

# Force UTF-8 encoding for Python logs
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

$ActorProcess = $null
$GameProcess = $null

try {
    Write-Host "[Runner] Bot level: $Level"
    Write-Host "[Runner] Map: $UEMap"
    Write-Host "[Runner] Target episodes: $Episodes"
    Write-Host "[Runner] Logs: $LogDir"

    # 防止與既有推論伺服器衝突
    $ExistingListener = Get-NetTCPConnection `
        -LocalPort $FramePort `
        -State Listen `
        -ErrorAction SilentlyContinue

    if ($ExistingListener) {
        throw "Port $FramePort is already in use."
    }

    # 先啟動 Python Actor
    $ActorProcess = Start-Process `
        -FilePath $PythonExe `
        -ArgumentList @(
            "-X", "utf8",
            "-u",
            "scripts/stream_infer.py",
            "--max-episodes", "$Episodes",
            "--frame-port", "$FramePort",
            "--action-port", "$ActionPort",
            "--event-port", "$EventPort",
            "--opponent-mode", "bot",
            "--bot-level", "$Level"
        ) `
        -WorkingDirectory $ProjectRoot `
        -RedirectStandardOutput $ActorLog `
        -RedirectStandardError $ErrorLog `
        -PassThru `
        -NoNewWindow

    Write-Host "[Runner] Actor PID: $($ActorProcess.Id)"

    if ($ShowLog) {
        $TailCommand = @"
`$Host.UI.RawUI.WindowTitle = "IMPALA - Level $Level - $Episodes Episodes"
Get-Content -LiteralPath '$ActorLog' -Encoding UTF8 -Tail 30 -Wait
"@

        $EncodedCommand = [Convert]::ToBase64String(
            [System.Text.Encoding]::Unicode.GetBytes(
                $TailCommand
            )
        )

        Start-Process `
            -FilePath "powershell.exe" `
            -ArgumentList @(
                "-NoExit",
                "-EncodedCommand",
                $EncodedCommand
            )
    }

    # 等待 Actor 完成模型載入及 TCP 監聽
    $Deadline = (Get-Date).AddSeconds(120)
    $ActorReady = $false

    while ((Get-Date) -lt $Deadline) {
        $ActorProcess.Refresh()

        if ($ActorProcess.HasExited) {
            Write-Host "[Runner] Actor exit code: $($ActorProcess.ExitCode)"

            if (Test-Path $ErrorLog) {
                Get-Content $ErrorLog -Encoding UTF8 -Tail 30
            }

            throw "Actor exited before becoming ready."
        }

        $Listener = Get-NetTCPConnection `
            -LocalPort $FramePort `
            -State Listen `
            -ErrorAction SilentlyContinue |
            Where-Object {
                $_.OwningProcess -eq $ActorProcess.Id
            }

        if ($Listener) {
            $ActorReady = $true
            break
        }

        Start-Sleep -Milliseconds 250
    }

    if (-not $ActorReady) {
        throw "Actor startup timeout."
    }

    Write-Host "[Runner] Actor ready. Launching UE..."

    # 啟動獨立遊戲程序
    $UEArguments = @(
        "`"$UEProject`"",
        $UEMap,
        "-game",
        "-windowed",
        "-FramePort=$FramePort",
        "-ActionPort=$ActionPort",
        "-EventPort=$EventPort"
    ) -join " "

    $GameProcess = Start-Process `
        -FilePath $UEExe `
        -ArgumentList $UEArguments `
        -PassThru

    Write-Host "[Runner] UE PID: $($GameProcess.Id)"
    Write-Host "[Runner] Session running..."

    # 持續監控兩個程序
    while ($true) {
        $ActorProcess.Refresh()
        $GameProcess.Refresh()

        if ($ActorProcess.HasExited) {
            if ($ActorProcess.ExitCode -ne 0) {
                throw "Actor exited with code $($ActorProcess.ExitCode)"
            }

            Write-Host "[Runner] Actor session completed."
            break
        }

        if ($GameProcess.HasExited) {
            throw "UE game exited unexpectedly."
        }

        Start-Sleep -Seconds 1
    }
}
finally {
    # 正常要求關閉這次啟動的 UE 遊戲視窗
    if ($null -ne $GameProcess) {
        $GameProcess.Refresh()

        if (-not $GameProcess.HasExited) {
            Write-Host "[Runner] Closing UE game..."

            [void]$GameProcess.CloseMainWindow()

            if (-not $GameProcess.WaitForExit(10000)) {
                Write-Host "[Runner] UE did not close. Terminating owned game process."

                $GameProcess.Kill()
                $GameProcess.WaitForExit()
            }
        }
    }

    # 異常結束時，避免 Python 背景程序殘留
    if ($null -ne $ActorProcess) {
        $ActorProcess.Refresh()

        if (-not $ActorProcess.HasExited) {
            Write-Host "[Runner] Stopping remaining actor process..."

            $ActorProcess.Kill()
            $ActorProcess.WaitForExit()
        }
    }

    Write-Host "[Runner] Session finished."
    Write-Host "[Runner] Logs saved to $LogDir"
}