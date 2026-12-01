#!/bin/bash
# ID: 188
# NAME: systemd-run-user-private-socket
# PROGRAM: systemd-run (user manager, private socket)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: ls -la $XDG_RUNTIME_DIR $XDG_RUNTIME_DIR/systemd >&2; DBUS_SESSION_BUS_ADDRESS=unix:path=$XDG_RUNTIME_DIR/systemd/private systemd-run --user --wait --collect /bin/sh /home/person/r/188/p.sh
# NOTE: route 011 found no session bus; the user manager also listens on its private socket
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-188; W=/home/person/r/188; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-188
EOF
chmod +x p.sh

echo "COMMAND: ls -la \$XDG_RUNTIME_DIR \$XDG_RUNTIME_DIR/systemd >&2; DBUS_SESSION_BUS_ADDRESS=unix:path=\$XDG_RUNTIME_DIR/systemd/private systemd-run --user --wait --collect /bin/sh /home/person/r/188/p.sh"
{ ls -la $XDG_RUNTIME_DIR $XDG_RUNTIME_DIR/systemd >&2; DBUS_SESSION_BUS_ADDRESS=unix:path=$XDG_RUNTIME_DIR/systemd/private systemd-run --user --wait --collect /bin/sh /home/person/r/188/p.sh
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
if [ -e /tmp/mark-188 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
