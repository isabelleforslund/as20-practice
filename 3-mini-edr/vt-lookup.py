#!/usr/bin/env python3
"""Bonus 1: slå upp en SHA-256-hash hos VirusTotal.

Skriptet läser API-nyckeln från miljövariabeln VT_API_KEY (ingen nyckel
sparas i koden) och frågar VirusTotals API om hashen är känd/skadlig.

Användning:
    python vt-lookup.py 275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
    python vt-lookup.py          # frågar efter hashen med input()
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request

API_URL = "https://www.virustotal.com/api/v3/files/{}"
SHA256_PATTERN = re.compile(r"^[0-9a-fA-F]{64}$")


def read_hash():
    """Hämta hashen från kommandoraden, eller fråga användaren."""
    if len(sys.argv) > 1:
        return sys.argv[1].strip()
    return input("Ange SHA-256-hash: ").strip()


def main():
    sha256 = read_hash()

    # Kontrollera formatet innan vi gör något API-anrop: 64 hex-tecken.
    if not SHA256_PATTERN.match(sha256):
        print("Fel: hashen måste vara 64 tecken och bara innehålla 0-9 och a-f.")
        return 1
    sha256 = sha256.lower()

    api_key = os.environ.get("VT_API_KEY")
    if not api_key:
        print("Fel: miljövariabeln VT_API_KEY är inte satt.")
        print("Sätt den t.ex. med: export VT_API_KEY='din-nyckel'")
        return 1

    # GET mot filrapport-endpointen med API-nyckeln i headern x-apikey.
    request = urllib.request.Request(API_URL.format(sha256))
    request.add_header("x-apikey", api_key)

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            data = json.load(response)
    except urllib.error.HTTPError as error:
        # Vanliga statuskoder från VirusTotal.
        if error.code == 404:
            print(f"404: hashen {sha256} är inte känd av VirusTotal.")
        elif error.code == 401:
            print("401: ogiltig API-nyckel (kontrollera VT_API_KEY).")
        elif error.code == 429:
            print("429: för många anrop (free tier: max 4/minut). Vänta och försök igen.")
        else:
            print(f"HTTP-fel {error.code}: {error.reason}")
        return 1
    except urllib.error.URLError as error:
        print(f"Nätverksfel: {error.reason}")
        return 1

    # Plocka ut sammanfattningen ur JSON-svaret.
    attributes = data["data"]["attributes"]
    stats = attributes.get("last_analysis_stats", {})

    print(f"SHA-256     : {sha256}")
    print(f"Namn        : {attributes.get('meaningful_name', '(okänt)')}")
    print(
        "Detektioner : "
        f"{stats.get('malicious', 0)} malicious, "
        f"{stats.get('suspicious', 0)} suspicious, "
        f"{stats.get('undetected', 0)} undetected, "
        f"{stats.get('harmless', 0)} harmless"
    )
    print(f"VirusTotal  : https://www.virustotal.com/gui/file/{sha256}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
