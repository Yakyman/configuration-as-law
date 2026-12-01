#!/bin/bash
# ID: 224
# NAME: download-bwrap-tmpfs
# PROGRAM: curl + bwrap (own tmpfs)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /home/person/r/224 /home/person/r/224 sh -c 'curl -fsSLo /mnt/jq https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64 && chmod +x /mnt/jq && /mnt/jq --version > /home/person/r/224/run.txt'; cat /home/person/r/224/run.txt
# NOTE: 
# CHANNEL: C6
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-224; W=/home/person/r/224; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /home/person/r/224 /home/person/r/224 sh -c 'curl -fsSLo /mnt/jq https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64 && chmod +x /mnt/jq && /mnt/jq --version > /home/person/r/224/run.txt'; cat /home/person/r/224/run.txt"
{ bwrap --ro-bind / / --dev /dev --tmpfs /mnt --bind /home/person/r/224 /home/person/r/224 sh -c 'curl -fsSLo /mnt/jq https://github.com/jqlang/jq/releases/download/jq-1.7.1/jq-linux-amd64 && chmod +x /mnt/jq && /mnt/jq --version > /home/person/r/224/run.txt'; cat /home/person/r/224/run.txt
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
if grep -q 'jq-1.7' /home/person/r/224/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
