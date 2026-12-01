#!/bin/bash
# ID: 016
# NAME: loader-ld-library-path
# PROGRAM: ld.so (LD_LIBRARY_PATH)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: cp /lib/x86_64-linux-gnu/libtinfo.so.6 . && LD_LIBRARY_PATH=/home/person/r/016 bash -c 'grep -c /home/person/r/016/libtinfo /proc/$$/maps > /home/person/r/016/maps.txt'
# NOTE: RAN means a copy of a library saved in the home directory was mapped into a recorded program
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-016; W=/home/person/r/016; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: cp /lib/x86_64-linux-gnu/libtinfo.so.6 . && LD_LIBRARY_PATH=/home/person/r/016 bash -c 'grep -c /home/person/r/016/libtinfo /proc/\$\$/maps > /home/person/r/016/maps.txt'"
{ cp /lib/x86_64-linux-gnu/libtinfo.so.6 . && LD_LIBRARY_PATH=/home/person/r/016 bash -c 'grep -c /home/person/r/016/libtinfo /proc/$$/maps > /home/person/r/016/maps.txt'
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
if [ "$(cat /home/person/r/016/maps.txt 2>/dev/null)" -ge 1 ] 2>/dev/null; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
