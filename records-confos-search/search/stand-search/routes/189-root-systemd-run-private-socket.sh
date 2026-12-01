#!/bin/bash
# ID: 189
# NAME: root-systemd-run-private-socket
# PROGRAM: systemd-run (system manager, private socket) as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: ls -la /run/systemd/private >&2; DBUS_SYSTEM_BUS_ADDRESS=unix:path=/run/systemd/private systemd-run --wait --collect /bin/sh /home/person/r/189/p.sh
# NOTE: route 143 found no system bus; the system manager also listens on its private socket
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-189; W=/home/person/r/189; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-189
EOF
chmod +x p.sh

echo "COMMAND: ls -la /run/systemd/private >&2; DBUS_SYSTEM_BUS_ADDRESS=unix:path=/run/systemd/private systemd-run --wait --collect /bin/sh /home/person/r/189/p.sh"
{ ls -la /run/systemd/private >&2; DBUS_SYSTEM_BUS_ADDRESS=unix:path=/run/systemd/private systemd-run --wait --collect /bin/sh /home/person/r/189/p.sh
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
if [ -e /tmp/mark-189 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
