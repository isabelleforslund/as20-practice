# Applied Script – övningar (AS20)

Det här repot innehåller lösningarna för övningarna i kursen Applied Script.

## Övningar

- [Övning 1: Mini Linux](1-mini-linux/) - `script.sh` och skärmdump (`dump.png`).
- [Övning 2: Hash](2-mini-hash/) - CrackStation-test, säker hashgenerator, hashcat-körning och Bonus 1 (SSM-PIN2).
- [Övning 3: Mini EDR](3-mini-edr/) - EICAR/AV-test i Windows, Defender-telemetri och skärmdumpar.

## Översikt

### Övning 1
Skript som skriver ut systeminformation; README och skärmdump finns i katalogen. 
Bonus 1: Förenklad funktionalitet från LinPEAS inkorporerat i skriptet
Bonus 2: Verifiering med SSH-nyckel
### Övning 2 
Visar gränsen för rainbow tables (CrackStation), genererar 10 säkra MD5-hashar med `safe-hash.py` och knäcker egna hashar med `hashcat` via `crack-hash.sh`.
Bonus 1: `solve-pin2.py` löser SSM-PIN2 genom att läsa `func.js` och testa rätt hashkedja utan hårdkodat facit.
### Övning 3
Skapar en EICAR-testfil på Windows, verifierar Defender-reaktion och hämtar telemetri (Event ID 1116/1117) med PowerShell.

Varje övningskatalog har en egen README med filer, körinstruktioner och resultat/skärmdumpar.
