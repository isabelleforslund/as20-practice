                                                                                                           
----------------------------------
 FELSÖKNING AV NÄTVERKSANSLUTNING                         
----------------------------------                                                                                        
Långsam nedladdning
-------------------------

Är alla interface anslutna?
	
	Extra viktigt att NAT är uppe och används som default route för nedladdningen

   JA -> Gå till nästa fråga                                                                                                   
   NEJ -> Anslut: sudo nmcli device connect <interface-id>  
   	
	Kolla status: nmcli device status                                                          
         
	1. Allt uppe - yey!
	2. En annan interface går ner istället

	Kolla profilerna i NetworkManager: nmcli -f NAME,UUID,TYPE,DEVICE connection show

	Edast en profil existerar?
	-> skapa separata profiler

        LÄGG TILL PROFIL

        sudo nmcli connection add type ethernet \                                                                           
         	con-name <namn_anslutning> \                                                                                           
         	ifname <inteface_id> \                                                                                        
       		802-3-ethernet.mac-address <MAC för interface> \                                                            
                ipv4.method auto \                                                                                          
         	ipv4.route-metric 100 \                                                                                     
              	ipv6.method auto                                                                                            
                                                                                           
	
	MODIFIERA PROFIL  
  	
	sudo nmcli connection modify "existerande anslutsningsnamn" \
 		connection.interface-name <interface_id> \
  		802-3-ethernet.mac-address <MAC för interface> \
  		ipv4.method auto \
  		ipv4.never-default yes \
  		ipv6.never-default yes

-----------------


Testa en annan nedladdningsserver

	netselect-apt 

Hittar snabbaste servern för nedladdning och uppdatering av debian.
		
Guide på https://linuxconfig.org/how-to-find-a-fastest-debian-linux-mirror-for-your-etc-apt-sources-list
