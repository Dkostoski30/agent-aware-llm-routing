<#
P5.4c (docs/task-cards/82-P5.4c-ui-on-laptop-2.md), on the second laptop: make ui, with the UI's /api proxied to the
app backend on laptop 1 (make app-forward-lan and windows\expose-app-backend.ps1 there) instead of localhost. The
presenter's browser, and the rehearsal's (windows\browser-server.ps1), open http://localhost:4200 on this laptop: the
session cookie is Secure (app.cookie_secure), which a browser keeps over plain HTTP for localhost only. Until Ctrl+C.

  powershell -ExecutionPolicy Bypass -File windows\ui-laptop2.ps1 -ProfileName demo -AppBackend <laptop 1's address>
#>
param(
    # The profile laptop 1's make up deployed; sim has no app backend (P2.10b).
    [Parameter(Mandatory = $true)]
    [ValidateSet("demo", "real")]
    [string]$ProfileName,
    [Parameter(Mandatory = $true)]
    [string]$AppBackend
)

$ErrorActionPreference = "Stop"
$Repo = Split-Path -Parent $PSScriptRoot
# versions.md's Node, which ui\package-lock.json was made with.
$Node = "v24.21.0"
# make app-forward-lan's port on laptop 1.
$BackendPort = 8081

$found = node --version
if ($found -ne $Node) {
    throw "Node is $found, versions.md pins $Node"
}
# Test-NetConnection warns when its ping goes unanswered; only the TCP answer counts here.
if (-not (Test-NetConnection -ComputerName $AppBackend -Port $BackendPort -InformationLevel Quiet `
        -WarningAction SilentlyContinue)) {
    throw ("nothing answers on ${AppBackend}:${BackendPort}: on laptop 1 run make app-forward-lan, then " +
        "windows\expose-app-backend.ps1 -Laptop2 <this laptop's address> as administrator")
}

# The model's name as make ui's yq reads it: model.name, two spaces into the top-level model block.
$model = $null
$inModel = $false
foreach ($line in Get-Content -Path (Join-Path $Repo "config\$ProfileName.yaml")) {
    if ($line -match "^\S") {
        $inModel = $line -eq "model:"
    } elseif ($inModel -and $line -match "^  name:\s*(\S+)\s*$") {
        $model = $Matches[1]
    }
}
if ($null -eq $model) {
    throw "config\$ProfileName.yaml has no model.name"
}

$ui = Join-Path $Repo "ui"
$profileJson = [ordered]@{ profile = $ProfileName; model = ($model -split "/")[-1] } | ConvertTo-Json -Compress
$proxy = [ordered]@{
    "/api" = [ordered]@{ target = "http://${AppBackend}:$BackendPort"; pathRewrite = @{ "^/api" = "" } }
} | ConvertTo-Json -Depth 3
# WriteAllText writes UTF-8 without the byte order mark Windows PowerShell's Set-Content would add.
[System.IO.File]::WriteAllText((Join-Path $ui "public\profile.json"), $profileJson + "`n")
[System.IO.File]::WriteAllText((Join-Path $ui "proxy.lan.json"), $proxy + "`n")

Push-Location $ui
try {
    npm ci --no-audit --no-fund
    if ($LASTEXITCODE -ne 0) {
        throw "npm ci failed"
    }
    npx --no-install ng serve --proxy-config proxy.lan.json
} finally {
    Pop-Location
}
