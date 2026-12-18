# Övning 3 – Mini EDR (G-nivå)

`av-test.py` skapar en EICAR-testfil (en ofarlig standardsträng som antivirus ska
reagera på), väntar och kontrollerar sedan om Microsoft Defender har tagit bort
eller låst filen. `get-telemetry.ps1` läser därefter Defender-händelser ur
Windows Event Log.

## Filer

- `av-test.py` – skapar EICAR-testfilen, skriver ut SHA-256/VirusTotal-länk och kontrollerar resultatet.
- `get-telemetry.ps1` – hämtar de senaste Defender-händelserna (Id 1116/1117) med `Get-WinEvent`.
- `dump.png` – terminalutskrift från körningen av `av-test.py`.
- `dump2.png` – verifiering av EICAR-hashen på VirusTotal.
- `dump3.png` – Defender-logg för händelse-ID **1116** (hot upptäckt).
- `dump4.png` – Defender-logg för händelse-ID **1117** (åtgärd utförd, t.ex. borttagning/karantän).
- `dump5.png` – telemetri-output från `get-telemetry.ps1` med händelserna 1116/1117.

## Körning (Windows)

Kräver Windows med Microsoft Defender aktivt (realtidsskydd på).

```powershell
python av-test.py
```

Förväntat: Defender reagerar och filen tas bort eller låses. Skriptet skriver ut
SHA-256, VirusTotal-länk och sitt eget resultat. Ett `Errno 22`/läsfel efter
väntan betyder att filen är låst eller karantänad – alltså ett **förväntat** resultat.

Telemetri:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\get-telemetry.ps1
```

`Set-ExecutionPolicy -Scope Process` gäller bara det aktuella PowerShell-fönstret
(kräver ingen admin) och behövs om lokala skript är blockerade.

`get-telemetry.ps1` använder:

```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id      = 1116, 1117
} -MaxEvents 4
```

## Resultat

- **Test:** EICAR-strängen (68 tecken) skrevs till `eicar.com`.
- **Hotnamn:** `EICAR-Test-File` / `EICAR-STANDARD-ANTIVIRUS-TEST-FILE`
  (exakt namn kan variera mellan Defender-versioner).
- **Åtgärd:** Defender reagerade och filen kunde inte längre läsas – den togs bort
  eller karantänades. `av-test.py` rapporterade detta som förväntat.
- **SHA-256:** `275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f`
- **VirusTotal:** https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

## Skärmdumpar

### 1. Terminalutskrift från `av-test.py`

Utskriften visar OS-kontroll, SHA-256, VirusTotal-länk, att testfilen skapades och
slutligen att Defender reagerade.

![Terminalutskrift från av-test.py](dump.png)

### 2. VirusTotal-verifiering

Hashen för EICAR-filen kontrolleras mot VirusTotal.

![VirusTotal-verifiering av EICAR-hashen](dump2.png)

### 3. Defender-logg – händelse-ID 1116 (hot upptäckt)

Händelsen visar att Defender upptäckte EICAR-testfilen.

![Defender-logg, händelse 1116](dump3.png)

### 4. Defender-logg – händelse-ID 1117 (åtgärd utförd)

Händelsen visar vilken åtgärd Defender utförde, t.ex. borttagning eller karantän.

![Defender-logg, händelse 1117](dump4.png)

### 5. Telemetri-output från `get-telemetry.ps1`

Utskriften i PowerShell visar resultatet av `Get-WinEvent` mot Defender-loggen:
de senaste händelserna med ID 1116 (hot upptäckt) och 1117 (åtgärd utförd),
med tid, nivå och meddelande.

![Telemetri-output från get-telemetry.ps1](dump5.png)
