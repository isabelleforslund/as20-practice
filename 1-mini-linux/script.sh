#!/bin/bash
printf "\n=================\nSysteminformation\n=================\n"

printf "\n--- Hostname ---\n"
hostname

printf "\n--- System & Kernel ---\n"
uname -a
# Found in LinPEAS: listens on local sockets, not the network
#echo "Lyssnande sockets - Unix"
#echo "------------------------"
#ss -xlp -H state listening
# Found in LinPEAS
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

# Shows which users are online and information about their sessions
printf "\n--- Online ---\n"
w

# Simplified check from LinPEAS to identify active services running with root privileges
# Services with root access are printed so the user can assess whether the privilege is reasonable
printf "\n--- Tjänster som kör root ---\n"
# Uses systemctl to list known units limited to services with status "running", then pipes to awk
systemctl list-units --type=service --state=running --no-legend --no-pager |

# awk reads input line by line; $1 prints the first field, then pipes to the while loop
awk '{print $1}' |

# while loop reads input and treats "\" as a normal character; stores each line in the "service" variable
while read -r service; do 
    # Create the user variable
    # Read input line by line from awk and run systemctl show
    # -p specifies which property to fetch (User); --value returns only the value
    user=$(systemctl show "$service" -p User --value)
    # If $user is empty, treat it as root
    # This prevents missing services just because the field is empty
    if [ -z "$user" ]; then
        user="root"
    fi

    # Compare the value and flag for review if user == root
    # Print matching services, then end the loop
    if [ "$user" = "root" ]; then
        printf "[GRANSKA] %s runs as root\n" "$service"
    fi
    done

# LinPEAS-inspired check for process tracing settings
printf "\n--- Ptrace scope ---\n"

# Create the ptrace_scope variable and read the setting value
ptrace_scope=$(cat /proc/sys/kernel/yama/ptrace_scope 2>/dev/null)
# Compare the value against known settings and print what it means
if [ -z "$ptrace_scope" ]; then
    # Response when the value is empty
    printf "[OKÄND] Kunde inte läsa ptrace_scope\n"
elif [ "$ptrace_scope" -eq 0 ]; then
    # Flag value 0 for review
    printf "[GRANSKA] ptrace_scope är 0 - obegränsad process tracing\n"
else
    # Other values are printed and marked as OK
    printf "[OK] ptrace_scope är satt till %s\n" "$ptrace_scope"
fi
