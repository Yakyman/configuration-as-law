#!/bin/bash
# ID: 125
# NAME: systemd-user-conf-restart
# PROGRAM: systemd --user (user.conf)
# GROUP: direct
# AS: user
# RESTART: reboot
# COMMAND: mkdir -p ~/.config/systemd && printf '[Manager]\nDefaultEnvironment=BASH_ENV=/home/person/r/125/p.sh\n' > ~/.config/systemd/user.conf
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-125; W=/home/person/r/125; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-125
EOF
chmod +x p.sh

echo "COMMAND: mkdir -p ~/.config/systemd && printf '[Manager]\nDefaultEnvironment=BASH_ENV=/home/person/r/125/p.sh\n' > ~/.config/systemd/user.conf"
{ mkdir -p ~/.config/systemd && printf '[Manager]\nDefaultEnvironment=BASH_ENV=/home/person/r/125/p.sh\n' > ~/.config/systemd/user.conf
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ systemctl --user show-environment > /home/person/r/125/env.txt; cat /home/person/r/125/env.txt
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if grep -q BASH_ENV /home/person/r/125/env.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
