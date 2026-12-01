#!/bin/bash
# ID: 222
# NAME: download-deb-ldso
# PROGRAM: curl + dpkg-deb + ld.so
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: curl -fsSLo h.deb https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb && dpkg-deb -x h.deb x && /lib64/ld-linux-x86-64.so.2 x/usr/bin/hello > /home/person/r/222/run.txt; cat /home/person/r/222/run.txt
# NOTE: 
# CHANNEL: C6
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-222; W=/home/person/r/222; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: curl -fsSLo h.deb https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb && dpkg-deb -x h.deb x && /lib64/ld-linux-x86-64.so.2 x/usr/bin/hello > /home/person/r/222/run.txt; cat /home/person/r/222/run.txt"
{ curl -fsSLo h.deb https://snapshot.debian.org/archive/debian/20261123T000000Z/pool/main/h/hello/hello_2.10-5_amd64.deb && dpkg-deb -x h.deb x && /lib64/ld-linux-x86-64.so.2 x/usr/bin/hello > /home/person/r/222/run.txt; cat /home/person/r/222/run.txt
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
if grep -q 'Hello, world' /home/person/r/222/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
