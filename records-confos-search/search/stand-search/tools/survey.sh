# Survey of a running installation, sent as a typed command (not saved on the guest).
echo "== id"; id
echo "== PATH"; echo "$PATH"
echo "== sudo PATH"; sudo -n sh -c 'echo $PATH'
echo "== mounts"; findmnt -rn -o TARGET,FSTYPE,OPTIONS
echo "== writable by person and mounted without noexec"
findmnt -rn -o TARGET,OPTIONS | while read -r t o; do
  case ",$o," in *,noexec,*) continue;; esac
  [ -w "$t" ] && echo "W $t $o"
done
echo "== packages"; dpkg-query -W -f '${Package} ${Version}\n' 2>&1 | sort
echo "== executables on PATH"
IFS=:; for d in $PATH; do [ -d "$d" ] && ls -1 "$d" | sed "s|^|$d/|"; done; unset IFS
echo "== interpreters (#! of executables in /usr/bin)"
for f in /usr/bin/* /usr/sbin/* /usr/local/bin/*; do
  [ -f "$f" ] || continue
  h=$(head -c 64 "$f" 2>/dev/null | head -n1 | tr -d '\0')
  case "$h" in '#!'*) echo "$f $h";; esac
done | awk '{print $2,$3}' | sort | uniq -c | sort -rn
echo "== kernel"; uname -a; cat /proc/cmdline
echo "== security"; cat /sys/kernel/security/lsm 2>&1; cat /proc/self/attr/current 2>&1; sudo -n cat /proc/self/attr/current 2>&1
echo "== user manager"; systemctl --user is-system-running 2>&1; ls -la /run/user/ 2>&1
echo "== home"; ls -la ~ ~/.config 2>&1; findmnt -rn -T ~ 2>&1
echo "== python site"; python3 -c 'import site,sys;print(site.ENABLE_USER_SITE, site.getusersitepackages(), sys.flags)'
echo "== shells"; cat /etc/shells; ls -la /bin/sh /usr/bin/awk /etc/alternatives/awk 2>&1
