#!/bin/bash
# ID: 205
# NAME: dpkg-unpack-root
# PROGRAM: dpkg --unpack as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: curl -fsSLo h.deb https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb && dpkg --unpack h.deb; dpkg-query -W hello > /home/person/r/205/q.txt; hello --version >> /home/person/r/205/q.txt
# NOTE: 
# CHANNEL: C1
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-205; W=/home/person/r/205; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: curl -fsSLo h.deb https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb && dpkg --unpack h.deb; dpkg-query -W hello > /home/person/r/205/q.txt; hello --version >> /home/person/r/205/q.txt"
{ curl -fsSLo h.deb https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb && dpkg --unpack h.deb; dpkg-query -W hello > /home/person/r/205/q.txt; hello --version >> /home/person/r/205/q.txt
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
if grep -q 'hello' /home/person/r/205/q.txt && grep -q 'GNU Hello' /home/person/r/205/q.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
