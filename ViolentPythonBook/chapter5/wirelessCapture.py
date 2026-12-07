from scapy.all import conf, sniff
from scapy.packet import Packet
from scapy.layers.dot11 import Dot11Beacon, Dot11ProbeReq
from scapy.layers.inet import TCP
from scapy.layers.dns import DNS

conf.iface = "mon0"

def pktPrint(pkt: Packet) -> None:
    if  pkt.haslayer(Dot11Beacon):
        print("[+] Detected 802.11 Beacon frame")
    elif pkt.haslayer(Dot11ProbeReq):
        print("[+] Detected 802.11 Probe Request frame")
    elif pkt.haslayer(TCP):
        print("[+] Detected as TCP packet")
    elif pkt.haslayer(DNS):
        print("[+] Detected a DNS packet")

sniff(prn=pktPrint)
