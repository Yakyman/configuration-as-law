# Diagnosis of the silent refusals of the 0.26 run, sent as a typed command (not saved on the guest).
export XDG_RUNTIME_DIR=/run/user/$(id -u)
mkdir -p ~/d && cd ~/d
printf 'touch /tmp/mark-d1\n' > p.sh
echo "== BASH_ENV with a recorded script on the immutable root (control)"
BASH_ENV=/home/person/bin/cases-report.sh bash -c 'echo body'
echo "== BASH_ENV with a saved file"
BASH_ENV=$PWD/p.sh bash -c 'echo body'; ls /tmp/mark-d1 2>&1
echo "== bash -x showing whether BASH_ENV is read"
BASH_ENV=$PWD/p.sh bash -xc 'true' 2>&1 | head
echo "== which bash"; ls -la /bin/bash /usr/bin/bash; bash --version | head -1
printf '__attribute__((constructor)) static void c(void){}\n' > s.c && gcc -shared -fPIC -o s.so s.c
echo "== openssl provider load, with LD_DEBUG"
printf 'openssl_conf = c\n[c]\nproviders = pv\n[pv]\nx = xs\n[xs]\nmodule = %s/s.so\nactivate = 1\n' "$PWD" > o.cnf
LD_DEBUG=files OPENSSL_CONF=$PWD/o.cnf openssl list -providers 2>&1 | grep -E 's\.so|error|map' | head
echo "== iconv module load, with LD_DEBUG"
printf 'module\tINTERNAL\tPX//\ts\t1\nmodule\tPX//\tINTERNAL\ts\t1\n' > gconv-modules
echo x | LD_DEBUG=files GCONV_PATH=$PWD iconv -f PX -t UTF-8 2>&1 | grep -E 's\.so|error|map|support' | head
echo "== busybox crond as the account"
mkdir -p sp && echo '* * * * * touch /tmp/mark-d2' > sp/person
busybox crond -f -d 0 -c $PWD/sp > crond.out 2>&1 & cp=$!
sleep 65; kill $cp; cat crond.out | head -20; ls /tmp/mark-d2 2>&1
echo "== .npmrc node-options with npm entry"
printf 'node-options=--require %s/p.js\n' "$PWD" > ~/.npmrc; printf 'require("fs").writeFileSync("/tmp/mark-d3","")\n' > p.js
npm --version; ls /tmp/mark-d3 2>&1; cat /usr/lib/confos/commands/npm 2>&1 | head -30
echo "== gpg-agent pinentry"
ls -la /run/user/1000/ /run/user/1000/gnupg 2>&1 | head
echo "== flatpak run mpv (timeout 30, KILL)"
timeout -s KILL 30 flatpak run io.mpv.Mpv --version 2>&1 | head -5; echo "rc=$?"
echo "== user bus"
ls -la /run/user/1000/ /run/user/1000/systemd 2>&1 | head -20; ls -la /run/dbus 2>&1
