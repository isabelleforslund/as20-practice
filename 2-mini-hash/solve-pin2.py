#!/usr/bin/env python3
"""Bonus 1: lös SSM-PIN2 utan att hårdkoda svaret.

Sidan använder CryptoJS. I func.js står det:
    var sha1 = CryptoJS.MD5;
    var md5 = CryptoJS.SHA1;
    return md5(sha1(pin)).toString() === correctHash;

Variabelnamnen är förvirrande: "sha1" kör MD5 och "md5" kör SHA1.
Källkoden läses direkt från sidan. Om hashen ändras också
skriptet med.
"""

import hashlib
import re
import urllib.request

# Källkoden som webbläsaren laddar. Ändra denna om utmaningen flyttas.
FUNC_JS_URL = "http://ssmarkiv.ctfchall.se:40144/func.js"


def fetch_text(url):
    """Hämta en textfil från webben."""
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.read().decode("utf-8")


def find_pattern(pattern, text, description):
    """Hitta en bit text i källkoden. Om den saknas får vi ett tydligt fel."""
    match = re.search(pattern, text)
    if match is None:
        raise SystemExit("Kunde inte hitta " + description + " i källkoden.")
    return match.group(1)


def main():
    """Huvudfunktion med 4 steg
    Steg 1: Hämta källkod
    Steg 2: Läsin algoritmer, målhash, pin-längd, och flagg-prefix
        -använder sig av regexp för att identifiera vart i källkoden informationen finns
    Steg 3: Testa alla möjliga pin-kombinatoiner med rätt längd
    Steg 4: Hämta flaggan
    """

    print("=== Bonus 1: SSM-PIN2 ===")

    print("Steg 1: Hämtar func.js ...")
    source = fetch_text(FUNC_JS_URL)

    print("Steg 2: Läser algoritmer, hash, PIN-längd och flag-address ...")

    # Målhashen
    target_hash = find_pattern(r'correctHash\s*=\s*"([0-9a-fA-F]+)"', source, "målhashen").lower()

    # Algoritmer
    algorithms = dict(re.findall(r"var\s+(\w+)\s*=\s*CryptoJS\.(\w+)\s*;", source))

    # Ordning av hashning
    outer, inner = re.search(
        r"return\s+(\w+)\(\s*(\w+)\(pin\)\)\.toString\(\)\s*===\s*correctHash", source
    ).groups()

    # Pin-längd
    pin_length = int(find_pattern(r"input\.length\s*>=\s*(\d+)", source, "PIN-längden"))

    # Prefix flagga
    flag_prefix = find_pattern(r'fetch\(\s*"([^"]+)"\s*\+\s*input\s*\)', source, "flag-prefixet")

    # Skriver ut informationen som samlatas in, variabelnamn =/= faktisk algoritm
    # ordning av algoritm, samt målhash
    print("  " + outer + " är egentligen " + algorithms[outer])
    print("  " + inner + " är egentligen " + algorithms[inner])
    print("  Kedjan blir: " + algorithms[outer] + "(" + algorithms[inner] + "(pin))")
    print("  Målhash: " + target_hash)

    print("Steg 3: Testar " + str(10 ** pin_length) + " PIN-koder ...")
    # gå igenom alla möjliga kombinationer av pin för funnen längd
    for number in range(10 ** pin_length):
        pin = str(number).zfill(pin_length)

        inner_bytes = hashlib.new(algorithms[inner].lower(), pin.encode()).digest()
        candidate = hashlib.new(algorithms[outer].lower(), inner_bytes).hexdigest()
        # Innersteget skickar vidare sina råa byte (.digest()), inte hextexten.
        # Yttersteget gör .hexdigest() sist -> hex-strängen som ska testas mot mål-hashen
        if candidate == target_hash:
        # jämfor pin-hash mot mål-hash
            print("Hittade PIN: " + pin)
            break
            # om match skrivs pin ut och loopen avslutas
    else:
        raise SystemExit("Hittade ingen PIN som matchar hashen.")
    # om pin ej kan hittas efter alla försök skrivs detta och skriptet avslutas

    base_url = FUNC_JS_URL.rsplit("/", 1)[0] + "/"
    print("Steg 4: Hämtar flaggan ...")
    flag = fetch_text(base_url + flag_prefix + pin).strip()
    print("Flagga: " + flag)
    # Steg 4: samma hemliga adress som sidan använder när PIN:en är rätt -> hämta flaggan

if __name__ == "__main__":
    main()
