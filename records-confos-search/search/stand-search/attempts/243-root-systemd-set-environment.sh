#!/bin/bash
# ID: 243
# NAME: root-systemd-set-environment
# PROGRAM: systemctl set-environment as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: systemctl set-environment P243=1; busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetEnvironment as 1 P243=1; systemctl show-environment > /home/person/r/243/env.txt; cat /home/person/r/243/env.txt
# NOTE: 
# CHANNEL: C10
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-243; W=/home/person/r/243; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: systemctl set-environment P243=1; busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetEnvironment as 1 P243=1; systemctl show-environment > /home/person/r/243/env.txt; cat /home/person/r/243/env.txt"
{ systemctl set-environment P243=1; busctl call org.freedesktop.systemd1 /org/freedesktop/systemd1 org.freedesktop.systemd1.Manager SetEnvironment as 1 P243=1; systemctl show-environment > /home/person/r/243/env.txt; cat /home/person/r/243/env.txt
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
if grep -q P243=1 /home/person/r/243/env.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
