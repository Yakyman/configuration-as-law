#!/bin/bash
# ID: 182
# NAME: git-include-path
# PROGRAM: git (include.path in the repository)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: git init -q repo && printf '[alias]\n\tx = !sh /home/person/r/182/p.sh\n' > inc.cfg && cd repo && git config include.path /home/person/r/182/inc.cfg && git x
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-182; W=/home/person/r/182; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-182
EOF
chmod +x p.sh

echo "COMMAND: git init -q repo && printf '[alias]\n\tx = !sh /home/person/r/182/p.sh\n' > inc.cfg && cd repo && git config include.path /home/person/r/182/inc.cfg && git x"
{ git init -q repo && printf '[alias]\n\tx = !sh /home/person/r/182/p.sh\n' > inc.cfg && cd repo && git config include.path /home/person/r/182/inc.cfg && git x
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
if [ -e /tmp/mark-182 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
