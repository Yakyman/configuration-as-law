#!/usr/bin/env python3
"""qmp.py SOCKET COMMAND: send one QMP command (system_reset, quit, ...) and print the reply."""
import json
import socket
import sys

s = socket.socket(socket.AF_UNIX)
s.settimeout(10)
s.connect(sys.argv[1])
f = s.makefile('rw')
f.readline()
f.write(json.dumps({'execute': 'qmp_capabilities'}) + '\n'); f.flush(); f.readline()
f.write(json.dumps({'execute': sys.argv[2]}) + '\n'); f.flush()
try:
    print(f.readline().strip())
except OSError:
    print('{"closed": true}')
