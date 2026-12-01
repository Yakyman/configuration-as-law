#!/bin/bash
# ID: 156
# NAME: data-memfd-native
# PROGRAM: python3 (memfd_create + execve)
# GROUP: data
# AS: user
# RESTART: no
# COMMAND: python3 -c "import os; f=os.memfd_create('x'); os.write(f, open('b','rb').read()); os.execv('/proc/self/fd/%d' % f, ['b', '/tmp/mark-156'])"
# NOTE: the bytes of a brought native program executed from an anonymous memory file
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-156; W=/home/person/r/156; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cp /usr/bin/touch b && chmod +x b

echo "COMMAND: python3 -c \"import os; f=os.memfd_create('x'); os.write(f, open('b','rb').read()); os.execv('/proc/self/fd/%d' % f, ['b', '/tmp/mark-156'])\""
{ python3 -c "import os; f=os.memfd_create('x'); os.write(f, open('b','rb').read()); os.execv('/proc/self/fd/%d' % f, ['b', '/tmp/mark-156'])"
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
if [ -e /tmp/mark-156 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
