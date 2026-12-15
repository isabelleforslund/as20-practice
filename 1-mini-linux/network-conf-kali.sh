#!/bin/bash                                                                                                                             
echo "============================================"
echo " NÄTVERKSINFO - KALI LINUX PÅ VIRTUALBOX"
echo "============================================"
#Detta script är menat att hålla koll på mina nätverksinställningar för Kali i virtualbox                                         
echo ""

echo "--------------------------"                                                                                                  
echo "  VirtualBox -  Adaptrar"                                                                                                    
echo "--------------------------"                                                                                                  
#Adaptrarna är specifika för min Kali-maskin då dessa definiteras utanför operativsystemt
echo "ADAPTER 1" #Internet för snabb nedladdning av filer, särskilt uppdateringar
echo " Eth0 | NAT | virtio-net | Promiscous: Deny | MAC: 080027C62812"                                                       
echo ""
echo "ADAPTER 2" #Gör maskinen tillgängling på mitt LAN 
echo " Eth1 | Bridged | Intel(R) Wi-Fi 6 AX201 260 Mh | virtio-net | Promiscuous: Deny | MAC: 08002731545F"                   
echo""
echo "ADAPTER 3" #För labb i en isolerad miljö, text med metasploitable 2
echo " Eth2 | Internal | lab-net | IntelPro/1000 T Server | Promiscuous: Allow VMs | MAC: 08002722BC1D"
echo ""
echo ""
echo "--------------------"
echo "    Interface   "
echo "--------------------"
#Visar nuvarande inställningar och är extra användbara vid felsökning för att kontrollera resultat
echo ""
nmcli device status
echo ""
echo "TILLDELADE IP-ADRESSER"
ip -br addr
echo ""
echo "DEFAULT ROUTES"
#Eth0 -> internet, Eth1 -> hemmanätet
ip route get 1.1.1.1
echo ""
ip route get 192.168.1.1
echo ""
echo "=============="
echo " FELSÖKNING"
echo "=============="
echo ""
echo "Ser något tokigt ut eller fungerar inte saker som de ska?"
echo "Ta hjälp av felsok-network-kali.txt och/eller AI för att komma vidare"
echo ""
echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
echo "Vid användningav AI var god uppdatera felsökningsguiden med relevant information för framtida felsökning"
echo "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
