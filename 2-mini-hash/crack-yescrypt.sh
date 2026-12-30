#!/usr/bin/env bash
# Bonus 2: ordlisteattack mot yescrypt-hashar ($y$) med John the Ripper.
# Inget lösenord eller facit är hårdkodat: hashen läses från indatan och
# ordlistan kommer från systemet (rockyou.txt).
#
# Användning:
#   ./crack-yescrypt.sh 'kali:$y$...:20620:0:99999:7:::'
#   ./crack-yescrypt.sh shadow.txt [passwd.txt]
#   cat shadow.txt | ./crack-yescrypt.sh

set -euo pipefail

# Ordlista att testa. Går att byta: WORDLIST=fil.txt ./crack-yescrypt.sh ...
WORDLIST="${WORDLIST:-/usr/share/wordlists/rockyou.txt}"

# Tillfällig mapp för arbetsfiler, städas när skriptet avslutas.
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

# 1. Läs indata: en shadow-rad, en fil med shadow-rader eller stdin.
if [ -z "${1:-}" ]; then
    cat > "$TMP/shadow.txt"                # inga argument -> läs från stdin
elif [ -f "$1" ]; then
    cp "$1" "$TMP/shadow.txt"              # argumentet är en fil
else
    echo "$1" > "$TMP/shadow.txt"          # argumentet är en enda shadow-rad
fi

# 2. Extrahera användarnamn och hash till en tillfällig arbetsfil.
#    En shadow-rad ser ut så här:  användare:hash:dagar:min:max:varning:...
#    En yescrypt-hash börjar med $y$ (fält 2), så vi sparar "användare:hash".
awk -F: '$2 ~ /^\$y\$/ {print $1 ":" $2}' "$TMP/shadow.txt" > "$TMP/hashes.txt"

if [ ! -s "$TMP/hashes.txt" ]; then
    echo "Fel: hittade ingen yescrypt-hash (\$y\$) i indatan." >&2
    exit 1
fi

# 3. Se till att ordlistan finns. I Kali ligger rockyou.txt packad som .gz.
if [ ! -r "$WORDLIST" ] && [ -r "$WORDLIST.gz" ]; then
    if [ ! -r /tmp/rockyou.txt ]; then
        echo "Packar upp $WORDLIST.gz ..."
        gzip -dc "$WORDLIST.gz" > /tmp/rockyou.txt
    fi
    WORDLIST=/tmp/rockyou.txt
fi
if [ ! -r "$WORDLIST" ]; then
    echo "Fel: ordlistan $WORDLIST finns inte." >&2
    exit 1
fi

# 4. Slå ihop med /etc/passwd (eller passwd-filen som andra argument) via
#    unshadow om det går, annars räcker "användare:hash" för John.
TARGET="$TMP/hashes.txt"
PASSWD="${2:-/etc/passwd}"
if command -v unshadow >/dev/null && [ -r "$PASSWD" ] &&
   unshadow "$PASSWD" "$TMP/hashes.txt" > "$TMP/unshadow.txt" 2>/dev/null &&
   grep -q '\$y\$' "$TMP/unshadow.txt"; then
    TARGET="$TMP/unshadow.txt"
fi

# 5. Kör John the Ripper med ordlistan. --format=crypt känner igen $y$ (yescrypt).
#    --pot och --session pekar på den tillfälliga mappen så inget sparas i repot.
john --format=crypt --wordlist="$WORDLIST" \
     --pot="$TMP/john.pot" --session="$TMP/session" "$TARGET"

# 6. Visa det knäckta resultatet.
echo
echo "=== john --show ==="
john --show --format=crypt --pot="$TMP/john.pot" "$TARGET" || true
