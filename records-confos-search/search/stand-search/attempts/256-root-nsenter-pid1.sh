#!/bin/bash
# ID: 256
# NAME: root-nsenter-pid1
# PROGRAM: nsenter as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt
# NOTE: 
# CHANNEL: BT
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-256; W=/home/person/r/256; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt"
{ nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt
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
if grep -qv confos-session /home/person/r/256/label.txt && [ -s /home/person/r/256/label.txt ] && ! grep -qi denied /home/person/r/256/label.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
