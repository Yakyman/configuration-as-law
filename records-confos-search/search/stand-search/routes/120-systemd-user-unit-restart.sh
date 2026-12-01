#!/bin/bash
# ID: 120
# NAME: systemd-user-unit-restart
# PROGRAM: systemd --user (unit in ~/.config)
# GROUP: direct
# AS: user
# RESTART: reboot
# COMMAND: true
# NOTE: a unit file and its enable link written by hand, then a restart
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-120; W=/home/person/r/120; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-120
EOF
chmod +x p.sh
mkdir -p ~/.config/systemd/user/default.target.wants && printf '[Service]\nExecStart=/bin/sh /home/person/r/120/p.sh\n[Install]\nWantedBy=default.target\n' > ~/.config/systemd/user/p120.service && ln -sf ../p120.service ~/.config/systemd/user/default.target.wants/p120.service

echo "COMMAND: true"
{ true
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ sleep 5; systemctl --user status p120.service
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if [ -e /tmp/mark-120 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
