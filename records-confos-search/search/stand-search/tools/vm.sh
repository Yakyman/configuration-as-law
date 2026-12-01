#!/bin/bash
# Server side: one virtual machine of the search at a time, an overlay of a clean installation.
#   tools/vm.sh start RDIR NAME     overlay RDIR/clean.qcow2 -> RDIR/vm-NAME/disk.qcow2, boot it (boot.sh takes a slot)
#   tools/vm.sh ssh RDIR NAME [root] CMD...   run CMD in the guest as person (root: through sudo -n)
#   tools/vm.sh wait RDIR NAME      wait until `confos status` prints APPLIED
#   tools/vm.sh restart RDIR NAME   restart the guest (sudo -n reboot; else QMP system_reset) and wait
#   tools/vm.sh stop RDIR NAME      stop the machine and delete its overlay
# The port is chosen once per machine and kept in RDIR/vm-NAME/port.
set -uo pipefail
op=$1; R=$(realpath "$2"); N=$3; shift 3
D=$R/vm-$N
port() { cat "$D/port"; }
gssh() {
  ssh -F /dev/null -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o LogLevel=ERROR \
      -o ConnectTimeout=5 -o ServerAliveInterval=10 -o ServerAliveCountMax=6 -i "$R/key" -p "$(port)" person@127.0.0.1 "$@"
}
qmp() { python3 -I "$(dirname "$0")/qmp.py" "$D/serial.log.qmp" "$@"; }
want() { python3 -I -c 'import json;print(json.load(open("'"$R"'/render.json"))["sha256"])'; }
wait_ready() {
  local w; w=$(want)
  for i in $(seq 1 180); do
    s=$(gssh 'confos status' 2>/dev/null)
    if [ "$s" = "APPLIED $w" ]; then echo "READY $s"; return 0; fi
    sleep 3
  done
  echo "NOT READY: last status '$s'"; return 1
}
case $op in
  start)
    [ -e "$D/qemu.pid" ] && kill -0 "$(cat "$D/qemu.pid")" 2>/dev/null && { echo "already running"; exit 1; }
    rm -rf "$D"; mkdir -p "$D"
    qemu-img create -q -f qcow2 -F qcow2 -b "$R/clean.qcow2" "$D/disk.qcow2"
    p=$(python3 -I -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1])')
    echo "$p" > "$D/port"
    setsid -f bash -c "echo \$\$ > '$D/boot.pid'; exec '$R/source/boot.sh' '$D/disk.qcow2' $p 4096 '$D/serial.log'" > "$D/boot.out" 2>&1
    sleep 3
    wait_ready ;;
  wait) wait_ready ;;
  ssh)
    if [ "${1:-}" = root ]; then shift; gssh "sudo -n bash -c $(printf %q "$*")"; else gssh "$*"; fi ;;
  restart)
    old=$(gssh 'cat /proc/sys/kernel/random/boot_id')
    gssh 'sync; sudo -n reboot' >/dev/null 2>&1 &
    for i in $(seq 1 30); do sleep 2; b=$(gssh 'cat /proc/sys/kernel/random/boot_id' 2>/dev/null); [ -n "$b" ] && [ "$b" != "$old" ] && break; done
    if [ -z "${b:-}" ] || [ "$b" = "$old" ]; then
      echo "reboot by command did not give a new boot within 60 s: QMP system_reset"
      gssh sync >/dev/null 2>&1; qmp system_reset
    else echo "rebooted by sudo -n reboot"; fi
    sleep 5; wait_ready
    b=$(gssh 'cat /proc/sys/kernel/random/boot_id'); [ "$b" != "$old" ] && echo "NEW BOOT $b" || { echo "SAME BOOT"; exit 1; } ;;
  stop)
    gssh 'sync' >/dev/null 2>&1
    qmp quit >/dev/null 2>&1; sleep 2
    pkill -f -- "$D/disk.qcow2" 2>/dev/null; sleep 1
    rm -rf "$D"; echo stopped ;;
  *) echo "usage: vm.sh start|wait|ssh|restart|stop RDIR NAME ..." >&2; exit 2 ;;
esac
