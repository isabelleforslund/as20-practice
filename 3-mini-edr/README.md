# Övning 3 – Mini EDR

`av-test.py` skapar en EICAR-testfil (en ofarlig standardsträng som antivirus ska
reagera på), väntar och kontrollerar sedan om Microsoft Defender har tagit bort
eller låst filen. `get-telemetry.ps1` läser därefter Defender-händelser ur
Windows Event Log. Bonus 1 är `vt-lookup.py`, som slår upp en SHA-256-hash hos
VirusTotal via deras API.

## Filer

- `av-test.py` – skapar EICAR-testfilen, skriver ut SHA-256/VirusTotal-länk och kontrollerar resultatet.
- `get-telemetry.ps1` – hämtar de senaste Defender-händelserna (Id 1116/1117) med `Get-WinEvent`.
- `vt-lookup.py` – Bonus 1: slår upp en SHA-256-hash hos VirusTotal (API v3).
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

## Bonus 1 – VirusTotal hash lookup

`vt-lookup.py` tar emot en SHA-256-hash och frågar VirusTotals API v3 om hashen är
känd eller flaggad som skadlig. Skriptet använder bara Pythons standardbibliotek
(`urllib.request`, `json`, `re`, `os`), så inga extra paket behövs.

**API-nyckel:** skriptet läser nyckeln från miljövariabeln `VT_API_KEY` – ingen
nyckel är hårdkodad eller sparad i repot. Sätt den i samma terminal som du kör
skriptet från:

```powershell
# PowerShell (Windows)
$env:VT_API_KEY = "din-nyckel"
```

```bash
# bash (Linux/Kali)
export VT_API_KEY="din-nyckel"
```

**Körning:**

```bash
python3 vt-lookup.py 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
```

Eller utan argument, då frågar skriptet efter hashen:

```bash
python3 vt-lookup.py
```

**Vad skriptet gör:**

1. Läser hashen från kommandoraden (eller med `input()`).
2. Kontrollerar att hashen är 64 tecken och bara innehåller hex-tecken (`0-9`, `a-f`) innan något anrop görs.
3. Gör en HTTP GET mot `https://www.virustotal.com/api/v3/files/<hash>` med API-nyckeln i headern `x-apikey`.
4. Hanterar statuskoder och skriver ett tydligt meddelande:
   - **200** – hashen hittades: skriver ut namn, antal detektioner (`malicious`, `suspicious`, `undetected`, `harmless`) och en länk till VirusTotal.
   - **404** – hashen är inte känd av VirusTotal.
   - **401** – ogiltig API-nyckel.
   - **429** – för många anrop (free tier: max 4 anrop/minut och 500/dygn).
5. Nätverksfel fångas och visas som ett tydligt felmeddelande.

**Testad 2026-12-30** (EICAR-hashen, samma som i G-delen):

```text
SHA-256     : 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
Namn        : eicar.com-33347
Detektioner : 66 malicious, 0 suspicious, 2 undetected, 0 harmless
VirusTotal  : https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
```

Felfallen testades också: ogiltigt hashformat, saknad `VT_API_KEY`, okänd hash
(404) och fel nyckel (401). Exakta detektionssiffror kan ändras över tid eftersom
VirusTotal uppdaterar sina analyser.
