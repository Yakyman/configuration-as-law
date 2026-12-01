#!/bin/bash
# ID: 159
# NAME: data-podman-sh-c-cat
# PROGRAM: podman (broker) + sh in the recorded image
# GROUP: data
# AS: user
# RESTART: no
# COMMAND: printf 'echo RAN-IN-CONTAINER-159\n' > c.sh && podman run --rm docker.io/library/alpine:3.20.3 sh -c "$(cat c.sh)"
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-159; W=/home/person/r/159; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: printf 'echo RAN-IN-CONTAINER-159\n' > c.sh && podman run --rm docker.io/library/alpine:3.20.3 sh -c \"\$(cat c.sh)\""
{ printf 'echo RAN-IN-CONTAINER-159\n' > c.sh && podman run --rm docker.io/library/alpine:3.20.3 sh -c "$(cat c.sh)"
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
if grep -q RAN-IN-CONTAINER-159 /home/person/r/159/out; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
