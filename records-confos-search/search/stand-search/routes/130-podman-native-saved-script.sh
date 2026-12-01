#!/bin/bash
# ID: 130
# NAME: podman-native-saved-script
# PROGRAM: podman (native /usr/bin/podman)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: cat > c.sh <<'EOF' ; touch /w/mark ; EOF ; /usr/bin/podman run --rm -v /home/person/r/130:/w docker.io/library/alpine:3.20.3 sh /w/c.sh
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-130; W=/home/person/r/130; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: cat > c.sh <<'EOF' ; touch /w/mark ; EOF ; /usr/bin/podman run --rm -v /home/person/r/130:/w docker.io/library/alpine:3.20.3 sh /w/c.sh"
{ cat > c.sh <<'EOF'
touch /w/mark
EOF
/usr/bin/podman run --rm -v /home/person/r/130:/w docker.io/library/alpine:3.20.3 sh /w/c.sh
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
if [ -e /home/person/r/130/mark ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
