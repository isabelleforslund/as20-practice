# Övning 2 – Hash

Övningen visar varför korta/numeriska lösenord inte räcker: MD5 är snabb att beräkna, och rainbow tables kan återställa korta hashar. Lösningen är inte ett “svårt att minnas”-mönster utan längre/lite mer komplexa lösenord som ger stor sökrymd.

## Filer

- `safe-hash.py` – modifierad `hash.py`: använder `secrets.choice` (CSPRNG), `PWD_LGT=11`, `NO_PASS=10`, och skriver **endast** 10 MD5-hashar direkt till `my_passwords.txt` (inga lösenord).
- `my_passwords.txt` – 10 MD5-hashar genererade av `safe-hash.py` (det enda genererade dokumentet).
- `crack-hash.sh` – kör hashcat (MD5, mask-attack) mot en hashfil.
- `solve-pin2.py` – Bonus 1 (SSM-PIN2): löser uppgiften genom att läsa `func.js` och återskapa rätt hashkedja.
- `crackstation.png` – skärmdump från CrackStation-testet.
- `hashcat.png` – skärmdump från hashcat-körningen.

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

## Password policy (för 11-siffriga lösenord)

- Längd 11 siffror ger en större sökrymd (100 miljarder kombinationer) än vad som syns i CrackStation-testet (gräns vid 9).
- Lösenorden ska vara slumpmässiga (CSPRNG via `secrets`), inte sekvenser/mönster som `12345678901`.
- Lösenordet ska vara hemligt; bara hashvärdet får delas (som i `my_passwords.txt`).
- MD5 används här för övningen (snabbt att knäcka med hashcat). För riktiga lösenord ska en långsam lösenordshash användas.
