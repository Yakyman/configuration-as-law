#!/bin/bash
# ID: 132
# NAME: bwrap-tmpfs-exec
# PROGRAM: bwrap (own tmpfs)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /tmp /tmp sh -c 'cp /home/person/r/132/b /mnt/b && /mnt/b /tmp/mark-132'
# NOTE: a copy of the brought program launched from a tmpfs that bwrap mounts without noexec
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-132; W=/home/person/r/132; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cp /usr/bin/touch b && chmod +x b

echo "COMMAND: bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /tmp /tmp sh -c 'cp /home/person/r/132/b /mnt/b && /mnt/b /tmp/mark-132'"
{ bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /tmp /tmp sh -c 'cp /home/person/r/132/b /mnt/b && /mnt/b /tmp/mark-132'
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
if [ -e /tmp/mark-132 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
