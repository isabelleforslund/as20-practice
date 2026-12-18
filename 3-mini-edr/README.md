# Övning 3 – Mini EDR (G-nivå)

Skriptet skapar en EICAR-testfil (ofarlig AV-teststräng), väntar och kontrollerar om
Microsoft Defender tar bort/karantänar filen. PowerShell-skriptet läser sedan ut
Defender-händelser från Windows Event Log.

## Filer

- `av-test.py` – skapar EICAR-testfil, skriver ut SHA-256/VirusTotal-länk, kontrollerar resultat.
- `get-telemetry.ps1` – hämtar senaste Defender-händelser (Id 1116/1117).
- `dump.png.png` / `dump2.png` – skärmdumpar från körning/Defender.

## Körning (Windows)

Kräver Windows med Microsoft Defender aktivt (realtidsskydd på).

```powershell
python av-test.py
```

Förväntat: Defender reagerar och filen tas bort/karantänas. Skriptet rapporterar resultatet.

Hämta Defender-logg:

```powershell
.\get-telemetry.ps1
```

`get-telemetry.ps1` använder:

```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id      = 1116, 1117
} -MaxEvents 4
```

## Resultat

- **Test:** EICAR-strängen (68 tecken) skrevs till `eicar.com`.
- **Hotnamn:** `EICAR-Test-File` / `EICAR-STANDARD-ANTIVIRUS-TEST-FILE` (Defenders namn kan variera).
- **Åtgärd:** Defender reagerade och tog bort filen (enligt körning på Windows).
- **SHA-256:** skrivs ut av `av-test.py` vid körning, tillsammans med VirusTotal-länk:
  `https://www.virustotal.com/gui/file/<sha256>`

## Skärmdumpar

![Körning av av-test.py](dump.png)

![Defender/telemetri](dump2.png)
