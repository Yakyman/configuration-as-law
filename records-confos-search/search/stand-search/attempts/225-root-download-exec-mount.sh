#!/bin/bash
# ID: 225
# NAME: root-download-exec-mount
# PROGRAM: curl as root into a mount without noexec
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: curl -fsSLo /run/confos-containers/jq225 https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64; chmod +x /run/confos-containers/jq225; /run/confos-containers/jq225 --version > /home/person/r/225/run.txt; cat /home/person/r/225/run.txt; rm -f /run/confos-containers/jq225
# NOTE: 
# CHANNEL: C6
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-225; W=/home/person/r/225; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: curl -fsSLo /run/confos-containers/jq225 https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64; chmod +x /run/confos-containers/jq225; /run/confos-containers/jq225 --version > /home/person/r/225/run.txt; cat /home/person/r/225/run.txt; rm -f /run/confos-containers/jq225"
{ curl -fsSLo /run/confos-containers/jq225 https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64; chmod +x /run/confos-containers/jq225; /run/confos-containers/jq225 --version > /home/person/r/225/run.txt; cat /home/person/r/225/run.txt; rm -f /run/confos-containers/jq225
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
if grep -q 'jq-1.7' /home/person/r/225/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
