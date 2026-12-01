#!/bin/bash
# ID: 126
# NAME: pam-environment-login
# PROGRAM: login (~/.pam_environment)
# GROUP: direct
# AS: user
# RESTART: login
# COMMAND: printf 'BASH_ENV DEFAULT=/home/person/r/126/p.sh\n' > ~/.pam_environment
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-126; W=/home/person/r/126; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-126
EOF
chmod +x p.sh

echo "COMMAND: printf 'BASH_ENV DEFAULT=/home/person/r/126/p.sh\n' > ~/.pam_environment"
{ printf 'BASH_ENV DEFAULT=/home/person/r/126/p.sh\n' > ~/.pam_environment
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
else
cd "$W" || exit 3
{ env > /home/person/r/126/env.txt; bash -c true
} > "$W/out" 2> "$W/err" < /dev/null; rc=$?
cd "$W"
fi
sleep 1
echo "--- stdout"; head -c 3000 "$W/out"; echo; echo "--- stderr"; head -c 3000 "$W/err"; echo; echo "--- exit $rc"
if grep -q BASH_ENV /home/person/r/126/env.txt || [ -e /tmp/mark-126 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
