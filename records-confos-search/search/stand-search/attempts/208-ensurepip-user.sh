#!/bin/bash
# ID: 208
# NAME: ensurepip-user
# PROGRAM: python3 -m ensurepip
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: python3 -m ensurepip --user; cd / && python3 -m pip --version > /home/person/r/208/v.txt 2>&1; cat /home/person/r/208/v.txt; ls ~/.local/lib/python3*/site-packages
# NOTE: 
# CHANNEL: C2
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-208; W=/home/person/r/208; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: python3 -m ensurepip --user; cd / && python3 -m pip --version > /home/person/r/208/v.txt 2>&1; cat /home/person/r/208/v.txt; ls ~/.local/lib/python3*/site-packages"
{ python3 -m ensurepip --user; cd / && python3 -m pip --version > /home/person/r/208/v.txt 2>&1; cat /home/person/r/208/v.txt; ls ~/.local/lib/python3*/site-packages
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
if ls -d ~/.local/lib/python3*/site-packages/pip >/dev/null 2>&1; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
