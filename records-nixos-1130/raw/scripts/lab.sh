#!/bin/sh
# All host state is relative to this script; no guest inventory is performed here.
exec 3<&0; exec python3 - "$0" "$@" <<'PY'
import os,sys,json,subprocess as sp,pathlib,fcntl,socket,time,signal,re,base64,uuid,shlex,shutil,io,tarfile
RUNNER=pathlib.Path(sys.argv[1]).resolve()
R=pathlib.Path(os.environ.get('CAL_LAB_ROOT', str(RUNNER.parent))).resolve()
A=sys.argv[2:]; B=R/'C1/base'; V=R/'C1/vms'; S=R/'slots'
for p in (B,V,S): p.mkdir(parents=True,exist_ok=True)
def fail(s): raise RuntimeError(s)
def call(a,**kw): return sp.run([str(x) for x in a],check=True,**kw)
def valid(n):
 if not re.fullmatch('[a-z][a-z0-9-]{0,39}',n): fail('Invalid name')
 return n
def read(p): return json.loads(p.read_text())
def save(p,m):
 t=p.with_suffix('.tmp'); t.write_text(json.dumps(m,indent=2)+'\n'); t.replace(p)
def alive(d):
 try:
  pid=int((d/'qemu.pid').read_text()); cmd=pathlib.Path(f'/proc/{pid}/cmdline').read_bytes()
  return str(d/'disk.qcow2').encode() in cmd
 except (OSError,ValueError): return False
def qmp(d,command):
 s=socket.socket(socket.AF_UNIX);s.settimeout(5);s.connect(str(d/'qmp.sock'));f=s.makefile('rwb',buffering=0); f.readline()
 for cmd in ('qmp_capabilities',command):
  f.write((json.dumps({'execute':cmd})+'\n').encode())
  while True:
   obj=json.loads(f.readline())
   if 'return' in obj: break
   if 'error' in obj: fail(str(obj['error']))
 s.close()
def worker(n):
 d=V/n;m=read(d/'meta.json');locks=[];os.chdir(R)
 for i in range(1,13):
  f=open(S/f'slot-{i}.lock','a')
  try:
   if sp.run(['flock','-n',str(f.fileno())],pass_fds=(f.fileno(),)).returncode:raise BlockingIOError()
   locks.append(f)
  except BlockingIOError:f.close()
  if len(locks)==m.get('slots',1):break
 if len(locks)!=m.get('slots',1):fail('No free VM slot')
 # flock descriptors are inherited by QEMU; locks survive the wrapper.
 for f in locks:os.set_inheritable(f.fileno(),True)
 cmd=['qemu-system-x86_64','-enable-kvm','-m',str(4096*len(locks)),'-smp',str(2*len(locks)),'-cpu','host','-display','none','-no-reboot','-drive',f'file={d}/disk.qcow2,format=qcow2,if=virtio','-serial',f'unix:{d}/serial.sock,server=on,wait=off','-qmp',f'unix:{d}/qmp.sock,server=on,wait=off','-pidfile',str(d/'qemu.pid'),'-netdev',f'user,id=primary,hostfwd=tcp:127.0.0.1:{m["port"]}-:{50000 if m["transport"]=="talos" else 22}','-device','virtio-net-pci,netdev=primary,mac=52:54:00:ca:10:01','-netdev','user,id=secondary,net=10.0.3.0/24','-device','virtio-net-pci,netdev=secondary,mac=52:54:00:ca:10:02']
 for extra in m.get('qemu_args',[]):cmd.append(extra)
 os.execvp(cmd[0],cmd)
def interpreter(script):
 first=script.split(b'\n',1)[0]
 return shlex.split(first[2:].decode()) if first.startswith(b'#!') else ['sh']
def shell_prompt(clean,m):
 if re.search(rb'(?:[#$]|CAL>)\s*$',clean):return True
 if m.get('system')!='opensuse':return False
 user=re.escape(m.get('user','user').encode())
 return re.search(rb'(?:^|[\r\n])'+user+rb'@[^\s:@]+:[^\r\n]*>\s*$',clean) is not None
def serial(d,m,script,root=False):
 token='CAL'+uuid.uuid4().hex
 s=socket.socket(socket.AF_UNIX);s.settimeout(1);s.connect(str(d/'serial.sock'))
 def send(data):
  # Stay below serial line throughput and let the guest drain its UART FIFO.
  for i in range(0,len(data),8):s.sendall(data[i:i+8]);time.sleep(.005)
 def receive_until(pattern,seconds):
  data=b'';deadline=time.monotonic()+seconds
  while time.monotonic()<deadline:
   try:
    chunk=s.recv(65536)
    if not chunk:fail('Serial disconnected')
    data+=chunk
   except socket.timeout:continue
   if pattern(data):return data
  fail('Serial timeout; VM retained; console tail='+repr(data[-600:]))
 if os.getenv('LAB_PASSIVE_BOOT_LOGIN')!='1':send(b'\x03\r')
 data=b'';deadline=time.monotonic()+int(os.getenv('LAB_LOGIN_TIMEOUT','45'))
 while time.monotonic()<deadline:
  try:
   chunk=s.recv(65536)
   if not chunk:fail('Serial disconnected')
   data+=chunk
  except socket.timeout:continue
  clean=re.sub(rb'\x1b\].*?(?:\x07|\x1b\\)',b'',data,flags=re.S)
  clean=re.sub(rb'\x1b\[[0-9;?]*[a-zA-Z]',b'',clean)
  if re.search(rb'login:\s*$',clean):send((m.get('user','user')+'\n').encode());data=b'';continue
  if re.search(rb'[Pp]assword:\s*$',clean):send((m.get('password','cal-test')+'\n').encode());data=b'';continue
  if shell_prompt(clean,m):break
 else:fail('Serial login timeout')
 runner=' '.join(shlex.quote(x) for x in interpreter(script))
 inner='printf %s "$payload" | base64 -d | '+runner
 if root and m.get('user','user')!='root':
  inner="printf '%s\\n' "+shlex.quote(m.get('password','cal-test'))+" | sudo -S -p '' sh -c "+shlex.quote('printf %s "$1" | base64 -d | '+runner)+' sh "$payload"'
 encoder='awk -v t='+shlex.quote(token)+' '+shlex.quote('{n+=length($0); printf "%sDATA%08d:%s:%s\\n",t,NR,$0,t} END {printf "%sCOUNT%d:%d\\n",t,NR,n}')
 receiver='printf "\\n'+token+'READY\\n"; payload=""; while IFS= read -r line; do [ "$line" = "'+token+'DATAEND" ] && break; payload="$payload$line"; done; printf "\\n'+token+'BEGIN\\n"; { '+inner+'; cal_rc=$?; printf "\\n'+token+'RC=%s\\n" "$cal_rc"; } 2>&1 | base64 | '+encoder+'; printf "'+token+'END\\n"; IFS= read -r ack; stty echo'
 # A noninteractive read loop consumes payload lines; interactive readline never
 # edits the base64 stream. Replace the login shell and log out after each call.
 setup='stty -echo; exec sh -c '+shlex.quote(receiver)+'\n'
 if len(setup)>3500:fail('Serial wrapper exceeds terminal line limit')
 send(setup.encode())
 receive_until(lambda x:re.search(rb'(?:^|[\r\n])'+(token+'READY').encode()+rb'\r?\n',x) is not None,15)
 encoded=base64.b64encode(script)
 for i in range(0,len(encoded),768):send(encoded[i:i+768]+b'\n')
 send((token+'DATAEND\n').encode())
 end=(token+'END').encode();start=(token+'BEGIN').encode()
 data=receive_until(lambda x:re.search(rb'(?:^|[\r\n])'+end+rb'\r?\n',x) is not None,int(os.getenv('LAB_RUN_TIMEOUT','3600')))
 send((token+'ACK\n').encode())
 s.close()
 match=re.search(rb'(?:^|[\r\n])'+start+rb'\r?\n(.*?)'+end+rb'\r?\n',data,re.S)
 if not match:fail('Missing serial frame')
 frame=match.group(1)
 prefix=token.encode()
 chunks=re.findall(prefix+rb'DATA([0-9]{8}):([A-Za-z0-9+/=]*):'+prefix+rb'\r?\n',frame)
 count=re.search(prefix+rb'COUNT([0-9]+):([0-9]+)\r?\n',frame)
 if not count or [int(n) for n,b in chunks]!=list(range(1,int(count[1])+1)) or sum(len(b) for n,b in chunks)!=int(count[2]):
  (d/'failed-frame.bin').write_bytes(data);fail('Incomplete serial data frame; VM retained')
 decoded=base64.b64decode(b''.join(b for n,b in chunks),validate=True)
 marker=('\n'+token+'RC=').encode()
 if marker not in decoded:
  (d/'failed-frame.bin').write_bytes(data)
  fail('Missing serial return status; frame bytes='+str(len(data))+'; decoded bytes='+str(len(decoded))+'; decoded tail='+repr(decoded[-500:]))
 out,rc=decoded.rsplit(marker,1)
 return out,int(rc.strip())
def run(d,script,root=False):
 m=read(d/'meta.json')
 if not alive(d):fail('VM is stopped')
 if m['transport']=='serial':return serial(d,m,script,root)
 if m['transport']=='talos':
  env=os.environ.copy();env['TALOSCONFIG']=str(R/m['talosconfig']);env['TALOS_ENDPOINTS']='127.0.0.1:'+str(m['port']);env['TALOS_NODES']=m.get('talos_node','10.0.2.15');env['PATH']=str(R/'C1/bin')+':'+env['PATH']
  env['TALOS_ENDPOINT']=env['TALOS_ENDPOINTS'];env['TALOS_NODE']=env['TALOS_NODES']
  wrapper=b'talosctl() { command talosctl --talosconfig "$TALOSCONFIG" --endpoints "$TALOS_ENDPOINTS" --nodes "$TALOS_NODES" "$@"; }\n'
  p=sp.run(['sh'],input=wrapper+script,stdout=sp.PIPE,stderr=sp.STDOUT,env=env,cwd=d,timeout=int(os.getenv('LAB_RUN_TIMEOUT','3600')));return p.stdout,p.returncode
 cmd=['ssh','-F','/dev/null','-o','BatchMode=yes','-o','StrictHostKeyChecking=no','-o','UserKnownHostsFile=/dev/null','-o','LogLevel=ERROR','-o','ConnectTimeout=5','-i',str(R/m['key']),'-p',str(m['port']),m.get('ssh_user',m.get('user','user'))+'@127.0.0.1',('sudo -n ' if root else '')+' '.join(shlex.quote(x) for x in interpreter(script))]
 p=sp.run(cmd,input=script,stdout=sp.PIPE,stderr=sp.STDOUT);return p.stdout,p.returncode
def start(n):
 d=V/n;m=read(d/'meta.json')
 if alive(d):return
 for p in ('qemu.pid','serial.sock','qmp.sock'):(d/p).unlink(missing_ok=True)
 with socket.socket() as sock:sock.bind(('127.0.0.1',0));m['port']=sock.getsockname()[1]
 save(d/'meta.json',m)
 unit='cal-c1-'+n+'-'+uuid.uuid4().hex[:8];m['unit']=unit;save(d/'meta.json',m)
 call(['systemd-run','--user','--quiet','--collect','--unit',unit,'--property=MemoryMax='+str(4608*m.get('slots',1))+'M','--property=StandardOutput=append:'+str(d/'qemu.log'),'--property=StandardError=append:'+str(d/'qemu.log'),str(RUNNER),'_worker',n])
 deadline=time.monotonic()+240
 while time.monotonic()<deadline:
  if alive(d):
   if m['transport']=='talos':
    try:
     old_timeout=os.environ.get('LAB_RUN_TIMEOUT');os.environ['LAB_RUN_TIMEOUT']='15'
     try:out,rc=run(d,b'talosctl version\n')
     finally:
      if old_timeout is None:os.environ.pop('LAB_RUN_TIMEOUT',None)
      else:os.environ['LAB_RUN_TIMEOUT']=old_timeout
     if rc==0:return
    except (OSError,RuntimeError,sp.TimeoutExpired):pass
   else:
    try:
     probe_keys=('LAB_RUN_TIMEOUT','LAB_LOGIN_TIMEOUT','LAB_PASSIVE_BOOT_LOGIN')
     old_probe={key:os.environ.get(key) for key in probe_keys}
     os.environ.update(LAB_RUN_TIMEOUT='15',LAB_LOGIN_TIMEOUT='240',LAB_PASSIVE_BOOT_LOGIN='1')
     try:out,rc=run(d,b'printf "ready\\n"\n')
     finally:
      for key,value in old_probe.items():
       if value is None:os.environ.pop(key,None)
       else:os.environ[key]=value
     if rc==0 and b'ready' in out:return
    except (OSError,RuntimeError):pass
  p=sp.run(['systemctl','--user','is-active',unit],stdout=sp.PIPE)
  if p.returncode and p.stdout.strip() not in (b'activating',):fail('VM failed to start; see qemu.log')
  time.sleep(2)
 fail('Boot/login timed out; VM retained')
def stop(n,cut=False):
 d=V/n
 if not alive(d):return
 if cut:
  os.kill(int((d/'qemu.pid').read_text()),signal.SIGKILL)
 else:
  if read(d/'meta.json')['transport']=='talos':
   out,rc=run(d,b'talosctl shutdown --wait=false\n')
   if rc:fail('Talos shutdown failed: '+out.decode(errors='replace'))
  elif read(d/'meta.json')['system']=='guix':
   old_timeout=os.environ.get('LAB_RUN_TIMEOUT');os.environ['LAB_RUN_TIMEOUT']='15'
   try:
    try:out,rc=run(d,b'herd power-off shepherd\n',True)
    except (RuntimeError,OSError):pass # Shutdown may close the console before a return marker.
   finally:
    if old_timeout is None:os.environ.pop('LAB_RUN_TIMEOUT',None)
    else:os.environ['LAB_RUN_TIMEOUT']=old_timeout
  elif read(d/'meta.json')['system']=='opensuse':
   old_timeout=os.environ.get('LAB_RUN_TIMEOUT');os.environ['LAB_RUN_TIMEOUT']='15'
   try:
    try:
     out,rc=run(d,b'systemctl --check-inhibitors=no poweroff --no-block\n',True)
    except (RuntimeError,OSError):pass # Console may close; QEMU exit below is still required.
    else:
     if rc and alive(d):fail('Native shutdown command failed')
   finally:
    if old_timeout is None:os.environ.pop('LAB_RUN_TIMEOUT',None)
    else:os.environ['LAB_RUN_TIMEOUT']=old_timeout
  else:qmp(d,'system_powerdown')
 deadline=time.monotonic()+(20 if cut else 120)
 while alive(d) and time.monotonic()<deadline:time.sleep(.3)
 if alive(d):fail('Shutdown timeout; use kill for immediate power cut')
def main():
 if not A:fail('Usage: lab.sh new NAME SYSTEM | run NAME [--root] | copy-out NAME PATH DIR | start/stop/kill/destroy NAME | list')
 op=A[0]
 if op=='_worker':worker(valid(A[1]));return
 if op=='list':
  print('name\tsystem\tstate')
  for d in sorted(V.iterdir()):
   if (d/'meta.json').exists():print(d.name,read(d/'meta.json')['system'],'running' if alive(d) else 'stopped',sep='\t')
  return
 n=valid(A[1]);d=V/n
 if op=='new':
  system=valid(A[2]); registry=system
  base=B/(registry+'.qcow2');m=read(B/(registry+'.json'))
  if base.stat().st_mode&0o222:fail('Backing image must be read-only')
  d.mkdir();call(['qemu-img','create','-q','-f','qcow2','-F','qcow2','-b',base,d/'disk.qcow2']);m['system']=system;save(d/'meta.json',m);start(n)
 elif op=='start':start(n)
 elif op in ('stop','kill'):stop(n,op=='kill')
 elif op=='destroy':
  stop(n);shutil.rmtree(d)
 elif op=='run':
  # stdin was preserved by the shell wrapper on fd 3.
  script=os.fdopen(3,'rb').read()
  with open(d/'run.lock','a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX);out,rc=run(d,script,'--root' in A[2:])
  sys.stdout.buffer.write(out);sys.exit(rc)
 elif op=='copy-out':
  path=A[2];dest=pathlib.Path(A[3]);dest.mkdir(parents=True,exist_ok=True)
  m=read(d/'meta.json')
  if m['transport']=='talos':
   command='talosctl read '+shlex.quote(path)+'\n'
   out,rc=run(d,command.encode(),True)
   if rc:fail('talosctl read failed')
   (dest/pathlib.PurePosixPath(path).name).write_bytes(out);return
  parent=str(pathlib.PurePosixPath(path).parent);leaf=pathlib.PurePosixPath(path).name
  command='set -e; test -e '+shlex.quote(path)+'; tar -C '+shlex.quote(parent)+' -cf - -- '+shlex.quote(leaf)+' | base64\n'
  out,rc=run(d,command.encode(),True)
  if rc:fail('Guest copy failed')
  with tarfile.open(fileobj=io.BytesIO(base64.b64decode(out))) as tf:tf.extractall(dest,filter='data')
 else:fail('Unknown operation')
try:
 if A and A[0] in ('new','start','destroy'):
  with open(R/('C1/'+valid(A[1])+'.lifecycle.lock'),'a') as lock:fcntl.flock(lock,fcntl.LOCK_EX);main()
 else:main()
except (RuntimeError,OSError,ValueError,sp.CalledProcessError,sp.TimeoutExpired,KeyError,IndexError) as e:
 print('lab: '+str(e),file=sys.stderr);sys.exit(1)
PY
