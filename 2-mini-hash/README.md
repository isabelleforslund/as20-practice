# Övning 2 – Hash

Övningen visar varför korta/numeriska lösenord inte räcker: MD5 är snabb att beräkna, och rainbow tables kan återställa korta hashar. Lösningen är inte ett “svårt att minnas”-mönster utan längre/lite mer komplexa lösenord som ger stor sökrymd.

## Filer

- `safe-hash.py` – modifierad `hash.py`: använder `secrets.choice` (CSPRNG), `PWD_LGT=11`, `NO_PASS=10`, och skriver **endast** 10 MD5-hashar direkt till `my_passwords.txt` (inga lösenord).
- `my_passwords.txt` – 10 MD5-hashar genererade av `safe-hash.py` (det enda genererade dokumentet).
- `crack-hash.sh` – kör hashcat (MD5, mask-attack) mot en hashfil.
- `solve-pin2.py` – Bonus 1 (SSM-PIN2): löser uppgiften genom att läsa `func.js` och återskapa rätt hashkedja.
- `crack-yescrypt.sh` – Bonus 2: ordlisteattack mot yescrypt-hashar i `/etc/shadow`-format med John the Ripper.
- `crackstation.png` – skärmdump från CrackStation-testet.
- `hashcat.png` – skärmdump från hashcat-körningen.
- `yescrypt.png` – skärmdump från John the Ripper-körningen mot yescrypt.

## CrackStation-gräns

Vi genererade MD5-hashar för slumpmässiga numeriska strängar med längd 3–20 med `hash.py` och matade in hasharna i CrackStation.

CrackStation återställde hasharna för längd 3–8. Från 9 tecken och uppåt hittades ingen träff – hashen räckte inte för att återställa lösenordet.

![CrackStation-resultat](crackstation.png)

## Säkra hashar (`safe-hash.py`)

`safe-hash.py` är baserad på `hash.py` men ändrad för att:
- använda `secrets.choice` i stället för `random.choice` (kryptografiskt stark slump),
- skapa 11-siffriga numeriska lösenord (`PWD_LGT=11`),
- skapa 10 hashar (`NO_PASS=10`),
- skriva bara MD5-hashar till `my_passwords.txt` (lösenord skrivs aldrig ut eller sparas).

Kör:

```bash
python3 safe-hash.py
```

Det skapar/ersätter `my_passwords.txt` med 10 rader (en MD5-hash per rad).

## Hashcat

`crack-hash.sh` kör hashcat i MD5-läge (`-m 0`) med mask-attack (`-a 3`). För våra 11-siffriga hashar används en mask med 11 siffror (`?d` = en siffra 0–9):

```bash
chmod +x crack-hash.sh
./crack-hash.sh my_passwords.txt ?d?d?d?d?d?d?d?d?d?d?d
```

![Hashcat-resultat](hashcat.png)

## Bonus 1 – SSM-PIN2

`solve-pin2.py` löser bonusutmaningen SSM-PIN2. Skriptet:

- hämtar `func.js` från utmaningen,
- läser ut målhash, PIN-längd, algoritm-alias och flagg-prefix med regex (ingen hårdkodad PIN/hash/flagga),
- identifierar kedjan `SHA1(MD5(pin))` (råa MD5-byte i steg 2, sedan hex-jämförelse),
- testar alla möjliga 6-siffriga PIN-koder (`000000`–`999999`) och hämtar flaggan från rätt endpoint.

Kör:

```bash
python3 solve-pin2.py
```

## Bonus 2 – Ordlisteattack mot yescrypt med John the Ripper

### Hashformatet (`$y$`)

Kursens exempelpost från `/etc/shadow`:

```text
kali:$y$j9T$usaPcD.bDqXgaTaDvVGid1$yhDKc5qBweKjG8AmcQbpkITvu4/2nSYTrT/98SgYln4:20620:0:99999:7:::
```

| Fält | Betydelse |
|---|---|
| `kali` | Användarnamn |
| `$y$` | Algoritm-ID för yescrypt (jämför `$1$` MD5, `$5$` SHA-256, `$6$` SHA-512 crypt) |
| `j9T$usaPcD.bDqXgaTaDvVGid1` | Parametrar och salt som gör hashen unik |
| `yhDKc5qBweKjG8AmcQbpkITvu4/2nSYTrT/98SgYln4` | Digest (själva lösenordshashen) |
| `20620:0:99999:7:::` | Shadow-policy: dagar sedan ändring, min/max giltighet, varning |

Yescrypt är en minnes- och tidsfördröjande KDF som gör varje gissning dyr, men skyddar inte mot svaga lösenord som finns i en ordlista. John the Ripper läser `$y$` med `--format=crypt` (generic crypt(3); `Cost 1 algorithm 10 = yescrypt` i utskriften).

### Skriptet `crack-yescrypt.sh`

Skriptet är skrivet rakt uppifrån och ned i sex numrerade steg (med svenska kommentarer). Det tar emot en shadow-rad, en fil med shadow-poster eller stdin och:

1. läser in indatan till en tillfällig fil,
2. extraherar användarnamn + hash (`$1:$2` från `/etc/shadow`-formatet) med `awk` till en tillfällig arbetsfil,
3. säkerställer att ordlistan finns: `/usr/share/wordlists/rockyou.txt`, eller packar upp `rockyou.txt.gz` till `/tmp/rockyou.txt` (miljövariabeln `WORDLIST` kan användas för att ange en annan ordlista),
4. slår i förekommande fall samman `/etc/passwd` (eller en passwd-fil angiven som andra argument) med de extraherade posterna via `unshadow`,
5. kör John the Ripper med ordlistan (`--format=crypt`, `--pot`/`--session` i den tillfälliga mappen) och visar träffen med `john --show`,
6. städar bort alla tillfälliga arbetsfiler vid avslut.

Inget lösenord, ingen målhash och inget facit är hårdkodat i skriptet.

Kör:

```bash
chmod +x crack-yescrypt.sh
./crack-yescrypt.sh 'kali:$y$...:20620:0:99999:7:::'
# eller: ./crack-yescrypt.sh shadow.txt [passwd.txt]
# eller: cat shadow.txt | ./crack-yescrypt.sh
```

### Körning och resultat

Ordlistan i Kali ligger packad som `/usr/share/wordlists/rockyou.txt.gz` (14 344 392 ord). Efter uppackning kördes skriptet mot kursens yescrypt-hash. Hela ordlistan ger en beräknad körtid på drygt 20 timmar på denna CPU (yescrypt är avsiktligt långsam), så körningen begränsades till de första 120 000 orden i oförändrad `rockyou`-ordning – en äkta ordlisteattack utan hårdkodat facit:

```bash
WORDLIST=/tmp/opencode/rockyou-120k.txt ./crack-yescrypt.sh \
  'kali:$y$j9T$usaPcD.bDqXgaTaDvVGid1$yhDKc5qBweKjG8AmcQbpkITvu4/2nSYTrT/98SgYln4:20620:0:99999:7:::'
```

John läste hashen som `Cost 1 algorithm 10 = yescrypt` och knäckte den på **10 min 50 s** (180,2 gissningar/s). `john --show` återgav **kali:kali** (lösenordet `kali` fanns i ordlistan). Detta bekräftar poängen: även en minneskrävande yescrypt-hash knäcks offline om lösenordet är svagt och finns i en ordlista.

![John the Ripper yescrypt-resultat](yescrypt.png)

## Password policy (för 11-siffriga lösenord)

- Längd 11 siffror ger en större sökrymd (100 miljarder kombinationer) än vad som syns i CrackStation-testet (gräns vid 9).
- Lösenorden ska vara slumpmässiga (CSPRNG via `secrets`), inte sekvenser/mönster som `12345678901`.
- Lösenordet ska vara hemligt; bara hashvärdet får delas (som i `my_passwords.txt`).
- MD5 används här för övningen (snabbt att knäcka med hashcat). För riktiga lösenord ska en långsam lösenordshash användas.
