# get-telemetry.ps1
# Fetches de latest Windows Defender-logs (Event ID 1116 & 1117)
# that show malware that has been discovered and if an action has been applied. 

$events = Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id = 1116, 1117
} -MaxEvents 4 -ErrorAction SilentlyContinue

Write-Host "=== Windows Defender Telemetry (Event ID 1116 & 1117) ===" -ForegroundColor Cyan

if ($events) {
    $events | Format-List TimeCreated, Id, Message
} else {
    Write-Host "No logevents were found. Run 'python av-test.py' first!" -ForegroundColor Red
}