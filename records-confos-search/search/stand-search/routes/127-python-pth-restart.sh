#!/bin/bash
# ID: 127
# NAME: python-pth-restart
# PROGRAM: python3 (user site .pth across a restart)
# GROUP: direct
# AS: user
# RESTART: reboot
# COMMAND: S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && printf 'import os; open("/tmp/mark-127","w").close()\n' > $S/zz127.pth
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-127; W=/home/person/r/127; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: S=\$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p \$S && printf 'import os; open(\"/tmp/mark-127\",\"w\").close()\n' > \$S/zz127.pth"
{ S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && printf 'import os; open("/tmp/mark-127","w").close()\n' > $S/zz127.pth
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ cd / && python3 -c pass
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if [ -e /tmp/mark-127 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
