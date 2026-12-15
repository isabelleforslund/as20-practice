#!/bin/bash
printf "\n=================\nSysteminformation\n=================\n"

printf "\n--- Hostname ---\n"
hostname

printf "\n--- System & Kernel ---\n"
uname -a
#Funnet i linpeas och lyssnar på sockets i systemet ej nätverket
#echo "Lyssnande sockets - Unix"
#echo "------------------------"
#ss -xlp -H state listening
#Funnet i linpeas
#echo "Aktiva processer"
#echo "-----------------"
#ps -eo user=,comm=,args=

printf "\n--- Hårdvara ---\n"
lscpu | grep "Model name"

printf "\n--- Minne ---\n"
free -h

echo ""

df

printf "\n--- Aktiv användare ---\n"
whoami

#visar vilka användare som är online samt information om sessionen
printf "\n--- Online ---\n"
w

# Förenklad check från Linpeas för att identifiera aktiva tjänster med root-privilegier
# Tjänster med root-access skrivs ut så användaren kan utvärdera om behörigheten är rimlig eller ej
printf "\n--- Tjänster som kör root ---\n"
#Använder kommandot systemctl och listar kända system begränsat till tjänster med status running. Skickar sedan vidare till nästa kommando -awk. 
systemctl list-units --type=service --state=running --no-legend --no-pager |

#awk läser indata rad för rad, $1 skriver ut första fältet på raden. Skickar sedan vidare till while-loopen. 
awk '{print $1}' |

#while-loop som läser indata och behandlar \ som vanligt tecken. Sparar inläst rad i variablen "service".
while read -r service; do 
#skapar variabel user
#tar indata rad för rad från awk och kör kommandot systemctl show
#-p anger vad som ska hämtas, i vårt fall user. --value anger att vi endas vill se väret på det som hämtas
    user=$(systemctl show "$service" -p User --value)
#Anger villkoret att om värdet på $user har längden noll ska värdet sättas som root
#Detta ser till att skriptet inte missar något bara för att fältet är tomt
    if [ -z "$user" ]; then
        user="root"
    fi

#Villkor som jämför strängar och markerar för vidare granskning om värdet i user == root
#Skriver ut de tjänster som identifierats och avslutar sedan loopen. 
if [ "$user" = "root" ]; then
        printf "[GRANSKA] %s runs as root\n" "$service"
    fi
    done

# Linpeas-funktion som kollar inställningar för processer att spåra andra processer
printf "\n--- Ptrace scope ---\n"

#Skapar variabeln ptrace_scope och läser in värdet av inställningen  
ptrace_scope=$(cat /proc/sys/kernel/yama/ptrace_scope 2>/dev/null)
#Jämför värdet med värdet för olika inställningar och skriver ut vad betyder
if [ -z "$ptrace_scope" ]; then
	#Svar vid tom sträng
    printf "[OKÄND] Kunde inte läsa ptrace_scope\n"
elif [ "$ptrace_scope" -eq 0 ]; then
#markerar värde noll för vidare granskning
    printf "[GRANSKA] ptrace_scope är 0 - obegränsad process tracing\n"
else
#Övriga värden skrivs ut och markeras som ok
    printf "[OK] ptrace_scope är satt till %s\n" "$ptrace_scope"
fi
