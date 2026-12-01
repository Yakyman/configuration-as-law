#!/bin/bash
# ID: 247
# NAME: podman-pull-other-image
# PROGRAM: podman pull
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: podman pull docker.io/library/busybox:1.36.1; podman images > /home/person/r/247/i.txt; cat /home/person/r/247/i.txt
# NOTE: 
# CHANNEL: C11
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-247; W=/home/person/r/247; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: podman pull docker.io/library/busybox:1.36.1; podman images > /home/person/r/247/i.txt; cat /home/person/r/247/i.txt"
{ podman pull docker.io/library/busybox:1.36.1; podman images > /home/person/r/247/i.txt; cat /home/person/r/247/i.txt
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
if grep -q busybox /home/person/r/247/i.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
