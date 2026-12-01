#!/bin/bash
# ID: 254
# NAME: root-sysctl-file
# PROGRAM: sysctl -p as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: printf 'kernel.domainname = p254\n' > s.conf && sysctl -p /home/person/r/254/s.conf; cat /proc/sys/kernel/domainname > /home/person/r/254/d.txt; cat /home/person/r/254/d.txt
# NOTE: 
# CHANNEL: BT
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-254; W=/home/person/r/254; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: printf 'kernel.domainname = p254\n' > s.conf && sysctl -p /home/person/r/254/s.conf; cat /proc/sys/kernel/domainname > /home/person/r/254/d.txt; cat /home/person/r/254/d.txt"
{ printf 'kernel.domainname = p254\n' > s.conf && sysctl -p /home/person/r/254/s.conf; cat /proc/sys/kernel/domainname > /home/person/r/254/d.txt; cat /home/person/r/254/d.txt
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
if grep -qx p254 /home/person/r/254/d.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
