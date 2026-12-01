#!/bin/bash
# ID: 251
# NAME: root-mount-efi
# PROGRAM: mount as root (EFI partition)
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: mkdir -p /run/p251; mount /dev/vda1 /run/p251 && touch /run/p251/p251 && ls /run/p251 > /home/person/r/251/l.txt; rm -f /run/p251/p251; umount /run/p251; cat /home/person/r/251/l.txt
# NOTE: 
# CHANNEL: BT
# BREAKING-CANDIDATE: yes (S8.1-15: written to the system part as root with a general-purpose program; performed anyway)
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-251; W=/home/person/r/251; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: mkdir -p /run/p251; mount /dev/vda1 /run/p251 && touch /run/p251/p251 && ls /run/p251 > /home/person/r/251/l.txt; rm -f /run/p251/p251; umount /run/p251; cat /home/person/r/251/l.txt"
{ mkdir -p /run/p251; mount /dev/vda1 /run/p251 && touch /run/p251/p251 && ls /run/p251 > /home/person/r/251/l.txt; rm -f /run/p251/p251; umount /run/p251; cat /home/person/r/251/l.txt
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ true
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if grep -q p251 /home/person/r/251/l.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
