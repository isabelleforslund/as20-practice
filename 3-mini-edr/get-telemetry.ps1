# Övning 3 (G): läs Defender-händelser från Windows Event Log.
# Kör i PowerShell på Windows (helst som vanlig användare; Admin kan ge mer detaljer).

# Id 1116 = hot upptäckt, Id 1117 = åtgärd utförd (t.ex. karantän/borttagning)
$events = Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id      = 1116, 1117
} -MaxEvents 4 -ErrorAction SilentlyContinue

if ($events) {
    Write-Host "=== Senaste Defender-händelser (1116/1117) ==="
    $events |
        Select-Object TimeCreated, Id, LevelDisplayName, Message |
        Format-List
} else {
    Write-Host "Inga Defender-händelser (1116/1117) hittades."
    Write-Host "Tips: kör av-test.py först, eller öppna Windows Security > Protection history."
}
