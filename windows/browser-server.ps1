<#
P5.4c (docs/task-cards/82-P5.4c-ui-on-laptop-2.md), on the second laptop: Playwright's server, whose Chromium the demo
rehearsal on laptop 1 drives (make demo-rehearsal BROWSER_HOST=<this laptop's address>). That Chromium opens this
laptop's own UI (windows\ui-laptop2.ps1), as the presenter's browser does. A firewall rule lets only laptop 1 reach the
server's port; adding or changing it needs a PowerShell opened as administrator, once per address of laptop 1. Until
Ctrl+C.

  powershell -ExecutionPolicy Bypass -File windows\browser-server.ps1 -Laptop1 <laptop 1's address>
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Laptop1
)

$ErrorActionPreference = "Stop"
$Repo = Split-Path -Parent $PSScriptRoot
# versions.md's Node, which windows\package-lock.json was made with.
$Node = "v24.21.0"
# The rule's one name, so the next run finds it.
$RuleName = "thesis rehearsal browser for laptop 1 (P5.4c)"

$found = node --version
if ($found -ne $Node) {
    throw "Node is $found, versions.md pins $Node"
}
# The port the rehearsal connects to: browser_port in its file, a top-level key.
$rehearsal = Join-Path $Repo "experiments\demo-rehearsal.yaml"
$portLine = Select-String -Path $rehearsal -Pattern "^browser_port:\s*(\d+)\s*$" | Select-Object -First 1
if ($null -eq $portLine) {
    throw "$rehearsal has no browser_port"
}
$port = [int]$portLine.Matches[0].Groups[1].Value

# Ignore: no rule yet is what a first run finds.
$rule = Get-NetFirewallRule -DisplayName $RuleName -ErrorAction Ignore
$allowed = $null
if ($null -ne $rule) {
    $allowed = ($rule | Get-NetFirewallAddressFilter).RemoteAddress
}
$rulePort = $null
if ($null -ne $rule) {
    $rulePort = ($rule | Get-NetFirewallPortFilter).LocalPort
}
if ($allowed -ne $Laptop1 -or $rulePort -ne "$port") {
    $identity = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
    if (-not $identity.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
        throw "the firewall rule for $Laptop1 on port $port is missing: run this once as administrator"
    }
    if ($null -ne $rule) {
        $rule | Remove-NetFirewallRule
    }
    # Any network profile, since Windows may call the home network public; the remote address keeps others out.
    New-NetFirewallRule -DisplayName $RuleName -Direction Inbound -Protocol TCP -LocalPort $port `
        -RemoteAddress $Laptop1 -Action Allow -Profile Any | Out-Null
    Write-Output "firewall: $Laptop1 may reach port $port"
}

Push-Location $PSScriptRoot
try {
    npm ci --no-audit --no-fund
    if ($LASTEXITCODE -ne 0) {
        throw "npm ci failed"
    }
    # The Chromium build this Playwright release pins, into %LOCALAPPDATA%\ms-playwright.
    npx --no-install playwright install chromium
    if ($LASTEXITCODE -ne 0) {
        throw "playwright install chromium failed"
    }
    npx --no-install playwright run-server --port $port --host 0.0.0.0
} finally {
    Pop-Location
}
