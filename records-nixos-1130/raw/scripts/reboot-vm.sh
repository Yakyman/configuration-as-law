#!/bin/sh
# usage: reboot-vm.sh NAME  -- issues `systemctl reboot` in the guest as root; QEMU runs with -no-reboot,
# so it exits at the guest's reset; the same disk is then started again.
n=$1; cd ~/VMs/p7-nixexp-1130
pid=$(cat C1/vms/$n/qemu.pid)
echo "reboot $n: qemu pid $pid, UTC=$(date -u +%FT%TZ)"
printf 'echo "guest: issuing systemctl reboot at $(date -u +%%FT%%TZ)"; (sleep 2; systemctl reboot) >/dev/null 2>&1 &\n' | ./lab.sh run $n --root; echo "reboot command lab rc=$?"
i=0; while [ -e /proc/$pid ] && [ $i -lt 120 ]; do sleep 1; i=$((i+1)); done
[ -e /proc/$pid ] && { echo "qemu $pid still alive after 120 s"; exit 1; }
echo "qemu $pid exited after ${i}s (guest reset), UTC=$(date -u +%FT%TZ)"
./lab.sh start $n; echo "start rc=$? UTC=$(date -u +%FT%TZ) new pid $(cat C1/vms/$n/qemu.pid)"
printf 'echo "boot id: $(cat /proc/sys/kernel/random/boot_id)"; uptime\n' | ./lab.sh run $n --root
