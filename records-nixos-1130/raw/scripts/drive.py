import socket,time,re,sys,pathlib
sock=sys.argv[1]
s=socket.socket(socket.AF_UNIX);s.settimeout(1)
for _ in range(120):
 try: s.connect(sock);break
 except (FileNotFoundError,ConnectionRefusedError): time.sleep(1)
else: raise SystemExit('no socket')
buf=b'';deadline=time.monotonic()+300
while time.monotonic()<deadline:
 s.sendall(b'\r')
 try: buf+=s.recv(65536)
 except TimeoutError: pass
 clean=re.sub(rb'\x1b\[[0-9;?]*[a-zA-Z]',b'',buf)
 if re.search(rb'[$#]\s*$',clean): break
 time.sleep(1)
else: raise SystemExit('installer shell timeout')
cmd=b'sudo mkdir -p /run/install-input /run/install-output; sudo mount -t 9p -o trans=virtio,version=9p2000.L input /run/install-input; sudo mount -t 9p -o trans=virtio,version=9p2000.L output /run/install-output; sudo bash /run/install-input/install.sh; sudo poweroff\n'
for i in range(0,len(cmd),8): s.sendall(cmd[i:i+8]);time.sleep(.01)
log=open(sys.argv[2],'wb');deadline=time.monotonic()+1800
while time.monotonic()<deadline:
 try:
  c=s.recv(65536)
  if not c: break
  log.write(c);log.flush()
 except TimeoutError: pass
 except OSError: break
