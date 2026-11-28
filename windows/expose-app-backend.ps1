<#
P5.4c (docs/task-cards/82-P5.4c-ui-on-laptop-2.md), on laptop 1, in a PowerShell opened as administrator: lets the
second laptop reach the app backend that make app-forward-lan serves inside WSL. WSL2 sits behind Windows' NAT, so
Windows forwards laptop 1's address on the home network, port 8081, to the WSL VM's address (netsh portproxy), and a
firewall rule lets only the second laptop in. WSL's address changes when WSL restarts: run it again after one.

  powershell -ExecutionPolicy Bypass -File windows\expose-app-backend.ps1 -Laptop2 <laptop 2's address>
  powershell -ExecutionPolicy Bypass -File windows\expose-app-backend.ps1 -Remove
#>
[CmdletBinding(DefaultParameterSetName = "Add")]
param(
    [Parameter(Mandatory = $true, ParameterSetName = "Add")]
    [string]$Laptop2,
    [Parameter(Mandatory = $true, ParameterSetName = "Remove")]
    [switch]$Remove
)

$ErrorActionPreference = "Stop"
# make app-forward-lan's port inside WSL, and the one windows\ui-laptop2.ps1's proxy calls on laptop 1.
$Port = 8081
# The rule's one name, so -Remove and the next run find what this one added.
$RuleName = "thesis app backend for laptop 2 (P5.4c)"

function Invoke-Netsh([string[]]$NetshArgs) {
    $output = & netsh.exe @NetshArgs
    if ($LASTEXITCODE -ne 0) {
        throw "netsh $($NetshArgs -join ' ') failed: $output"
    }
    $output
}

# Every portproxy entry that listens on the port, whatever address an earlier run gave it.
function Remove-Forward {
    foreach ($line in Invoke-Netsh @("interface", "portproxy", "show", "v4tov4")) {
        if ($line -match "^\s*(\d+\.\d+\.\d+\.\d+)\s+$Port\s+") {
            Invoke-Netsh @("interface", "portproxy", "delete", "v4tov4", "listenaddress=$($Matches[1])",
                "listenport=$Port") | Out-Null
            Write-Output "removed the portproxy on $($Matches[1]):$Port"
        }
    }
    # Ignore: no rule yet is what a first run finds.
    Get-NetFirewallRule -DisplayName $RuleName -ErrorAction Ignore | Remove-NetFirewallRule
}

$identity = [Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()
if (-not $identity.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    throw "run it in a PowerShell opened as administrator: the portproxy and the firewall rule need it"
}

Remove-Forward
if ($Remove) {
    Write-Output "laptop 2 no longer reaches the app backend"
    return
}

# The portproxy is served by the IP Helper service.
if ((Get-Service -Name iphlpsvc).Status -ne "Running") {
    throw "the IP Helper service (iphlpsvc) is not running: Start-Service iphlpsvc"
}
# Laptop 1's address on the way to laptop 2, wired or Wi-Fi, not WSL's virtual adapter.
$lan = (Find-NetRoute -RemoteIPAddress $Laptop2 | Where-Object IPAddress | Select-Object -First 1).IPAddress
# eth0 is the WSL VM's adapter on Windows' NAT; the cluster's own adapters (cni0, flannel) are not reachable from here.
$wslLine = wsl.exe -e sh -c "ip -4 -o addr show eth0"
if ($wslLine -notmatch "inet (\d+\.\d+\.\d+\.\d+)/") {
    throw "WSL has no eth0 address: $wslLine"
}
$wsl = $Matches[1]
# Test-NetConnection warns when its ping goes unanswered; only the TCP answer counts here.
if (-not (Test-NetConnection -ComputerName $wsl -Port $Port -InformationLevel Quiet -WarningAction SilentlyContinue)) {
    throw "nothing answers on ${wsl}:$Port in WSL: run make app-forward-lan there first"
}

Invoke-Netsh @("interface", "portproxy", "add", "v4tov4", "listenaddress=$lan", "listenport=$Port",
    "connectaddress=$wsl", "connectport=$Port") | Out-Null
# Any network profile, since Windows may call the home network public; the remote address is what keeps others out.
New-NetFirewallRule -DisplayName $RuleName -Direction Inbound -Protocol TCP -LocalAddress $lan -LocalPort $Port `
    -RemoteAddress $Laptop2 -Action Allow -Profile Any | Out-Null

Write-Output "laptop 2 ($Laptop2) reaches the app backend at ${lan}:$Port (WSL ${wsl}:$Port)"
Write-Output "on laptop 2: powershell -ExecutionPolicy Bypass -File windows\ui-laptop2.ps1 -ProfileName <demo|real> -AppBackend $lan"
