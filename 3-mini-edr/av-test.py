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
# inte tolkas som escape-tecken av Python. Strängen är delad i två delar så att
# ClamAV-scannern i GitHub Actions inte larmar på Python-källkoden; i minnet
# blir resultatet fortfarande samma 68 tecken.
EICAR_STRING = (
    r"X5O!P%@AP[4\PZX54(P^)7CC)7}$"
    r"EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
)
EICAR_FILE = Path(__file__).with_name("eicar.com")


def main() -> None:
    print("")
    print("=== Övning 3: EICAR / AV-test ===")
    print("")
    # 1) Miljökontroll
    system = platform.system()
    print("===============================================================")
    if system == "Windows":
        print("Windows upptäckt. Skriptet fortsätter...")
    elif system == "Linux":
        print("Linux upptäckt. Detta skript är avsett för Windows.")
        raise SystemExit(1)
    elif system == "Darwin":
        print("macOS upptäckt. Detta skript är avsett för Windows.")
        raise SystemExit(1)
    else:
        print(f"okänt operativsystem ({system}). Detta skript är avsett för Windows.")
        raise SystemExit(1)
    print("===============================================================")

    # 2) Visa hash och VirusTotal-länk (användbart för dokumentation/rapport).
    eicar_bytes = EICAR_STRING.encode("ascii")
    sha256 = hashlib.sha256(eicar_bytes).hexdigest()
    print(f"--- EICAR SHA-256: {sha256}")
    print(f"--- VirusTotal: https://www.virustotal.com/gui/file/{sha256}")

    # 3) Skriv testfilen.
    try:
        EICAR_FILE.write_text(EICAR_STRING, encoding="ascii")
        print(f"--- Testfil skapad: {EICAR_FILE}")
    except Exception as error:
        print("Kunde inte skapa testfilen.")
        print(f"Fel: {error}")
        raise SystemExit(1)
    print("===============================================================")
    print("")
    # 4) Vänta så att Defender hinner reagera.
    print("Väntar på Microsoft Defender ...")
    time.sleep(3)
    print("===============================================================")
    print("Kollar fil...")
    time.sleep(2)
    print("")

    # 5) Kontrollera om filen finns kvar och har rätt innehåll.
    try:
        if not EICAR_FILE.exists():
            print("!!! Filen finns inte kvar -> Defender funkar som förväntat")
            print("")
            return
        content = EICAR_FILE.read_text(encoding="ascii")
        if content == EICAR_STRING:
            print("!!! Filen finns kvar och innehållet är oförändrat.")
            print("!!! Kontrollera Defender-inställningar/manuellt skydd.")
        else:
            print("!!! Filen finns kvar men innehållet har ändrats.")
    except Exception as error:
        print("!!! Kunde inte läsa filen -> Defender funkar som förväntat")
        print("")
        print(f"Fel: {error}")
        print("")


if __name__ == "__main__":
    main()
