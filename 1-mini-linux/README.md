# Övning 1 – Mini Linux

`script.sh` är ett recon-skript som skriver ut information om systemet och användaren, kollar efter tjänster med root-privilegier samt inställning för process tracing.

## Körning

```bash
chmod +x script.sh
./script.sh
```

Kör skriptet i en Linux-miljö (t.ex. Kali/Ubuntu). Viss systeminformation kan se olika ut beroende på miljö och behörigheter.

## Skärmdump

![Skärmdump-script.sh](dump.png)

## Bonus 1 – LinPEAS-analys och utökat script

Två kontroller i `script.sh` är inspirerade av LinPEAS (`linpeas.sh`, PEASS-ng) och förenklade för eget bruk. Källa: <https://github.com/peass-ng/PEASS-ng/tree/master/linPEAS>.

| Kontroll i `script.sh` | Kommando/rader (förenklat ur LinPEAS-idé) | Syfte |
|---|---|---|
| Tjänster som kör som root | `systemctl list-units --type=service --state=running --no-legend --no-pager` → `awk '{print $1}'` → loop → `systemctl show "$service" -p User --value` (tomt värde behandlas som `root`) | Hitta aktiva tjänster som kör med root-privilegier och flagga `[GRANSKA]`. |
| Ptrace-scope | `cat /proc/sys/kernel/yama/ptrace_scope` + jämförelse av värde (`0` = obegränsad tracing) | Kontrollera om process-tracing är öppet (`0`) eller begränsat. |

Motsvarande kommentarer finns i `script.sh` vid båda blocken (“Förenklad check från Linpeas...” och “Linpeas-funktion...”).

## Bonus 2 – Signerade commits (SSH)

Commits i repot signeras med SSH-nyckel (Ed25519).

- Nyckel skapad med: `ssh-keygen -t ed25519 -C "<din@epost.com>"` (`-t ed25519` väljer Ed25519-nyckeltyp).
- Git konfigurerat för SSH-signering:
  - `git config --global gpg.format ssh`
  - `git config --global user.signingkey ~/.ssh/id_ed25519.pub`
  - `git config --global commit.gpgsign true`
- Lokal verifiering:

```bash
git log --show-signature -1
```

Exempel (verifierad commit):

```text
Good "git" signature for isabelle.forslund@gmail.com with ED25519 key SHA256:3CXhGfAn5sYoCfpGy/6/ct430jx2pt+X0ia4gifxl/M
```

På GitHub visas commits som **Verified** när den publika nyckeln är uppladdad som *Signing key*.
