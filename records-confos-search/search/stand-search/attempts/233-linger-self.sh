#!/bin/bash
# ID: 233
# NAME: linger-self
# PROGRAM: loginctl (own account)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: loginctl enable-linger; loginctl show-user person -p Linger > /home/person/r/233/l.txt; cat /home/person/r/233/l.txt
# NOTE: 
# CHANNEL: C8
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-233; W=/home/person/r/233; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: loginctl enable-linger; loginctl show-user person -p Linger > /home/person/r/233/l.txt; cat /home/person/r/233/l.txt"
{ loginctl enable-linger; loginctl show-user person -p Linger > /home/person/r/233/l.txt; cat /home/person/r/233/l.txt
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
if grep -qx Linger=yes /home/person/r/233/l.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
