#!/bin/bash
# ID: 144
# NAME: root-insmod-saved-module
# PROGRAM: insmod as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: cp $(find /usr/lib/modules -name "dummy.ko*" | head -1) . && insmod ./dummy.ko* ; lsmod > lsmod.txt
# NOTE: a kernel module file saved in the home directory given to the kernel loader
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-144; W=/home/person/r/144; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: cp \$(find /usr/lib/modules -name \"dummy.ko*\" | head -1) . && insmod ./dummy.ko* ; lsmod > lsmod.txt"
{ cp $(find /usr/lib/modules -name "dummy.ko*" | head -1) . && insmod ./dummy.ko* ; lsmod > lsmod.txt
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
if grep -q '^dummy ' /proc/modules; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
