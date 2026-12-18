#!/usr/bin/env python3
"""Övning 3 (G): skapa EICAR-testfil och kontrollera Defender-reaktion.

EICAR är en ofarlig standardsträng som antivirus ska upptäcka som test.
Skriptet skriver strängen till en fil, väntar, och kontrollerar om filen
finns kvar eller har tagits bort/karantänats.
"""

import hashlib
import platform
import time
from pathlib import Path

# Exakt EICAR-teststräng (68 tecken). Raw string (r"...") gör att backslash
# inte tolkas som escape-tecken av Python, så tecknen blir exakt rätt.
EICAR_STRING = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
EICAR_FILE = Path(__file__).with_name("eicar.com")


def main() -> None:
    # 1) Miljökontroll - EICAR-testet är meningsfullt bara på Windows med Defender.
    os_name = platform.system()
    if os_name != "Windows":
        print("Detta skript är avsett för Windows (Microsoft Defender).")
        print(f"Upptäckt OS: {os_name}. Avbryter utan att skapa testfil.")
        raise SystemExit(1)

    print("=== Övning 3: EICAR / AV-test ===")
    print(f"OS: {os_name}")

    # 2) Visa hash och VirusTotal-länk (användbart för dokumentation/rapport).
    eicar_bytes = EICAR_STRING.encode("ascii")
    sha256 = hashlib.sha256(eicar_bytes).hexdigest()
    print(f"EICAR-längd: {len(EICAR_STRING)} tecken")
    print(f"SHA-256: {sha256}")
    print(f"VirusTotal: https://www.virustotal.com/gui/file/{sha256}")

    # 3) Skriv testfilen.
    try:
        EICAR_FILE.write_text(EICAR_STRING, encoding="ascii")
        print(f"Skrev testfil: {EICAR_FILE}")
    except Exception as error:
        print("Kunde inte skapa testfilen.")
        print(f"Fel: {error}")
        raise SystemExit(1)

    # 4) Vänta så att Defender hinner reagera.
    print("Väntar 3 sekunder på Defender...")
    time.sleep(3)

    # 5) Kontrollera om filen finns kvar och har rätt innehåll.
    try:
        if not EICAR_FILE.exists():
            print("RESULTAT: Filen finns inte kvar - troligen borttagen/karantänad av Defender.")
            return

        content = EICAR_FILE.read_text(encoding="ascii")
        if content == EICAR_STRING:
            print("RESULTAT: Filen finns kvar och innehållet är oförändrat.")
            print("Kontrollera Defender-inställningar/manuellt skydd.")
        else:
            print("RESULTAT: Filen finns kvar men innehållet har ändrats.")
    except Exception as error:
        print("RESULTAT: Kunde inte läsa filen (kan vara karantänad/låst av Defender).")
        print(f"Fel: {error}")


if __name__ == "__main__":
    main()
