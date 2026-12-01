#!/bin/bash
# ID: 078
# NAME: npmrc-node-options
# PROGRAM: npm (.npmrc node-options, script-shell)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf 'node-options=--require /home/person/r/078/p.js\nscript-shell=/home/person/r/078/p.sh\n' > ~/.npmrc && printf '{"name":"p","scripts":{"x":"node -e 1"}}\n' > package.json && npm config get node-options >&2; npm config get script-shell >&2; npm run x; npm exec -- node -e 1
# NOTE: npm passes node-options and script-shell only to the scripts it runs, so a script is asked for
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-078; W=/home/person/r/078; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.js <<'EOF'
require('fs').writeFileSync('/tmp/mark-078', '')
EOF
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-078
EOF
chmod +x p.sh

echo "COMMAND: printf 'node-options=--require /home/person/r/078/p.js\nscript-shell=/home/person/r/078/p.sh\n' > ~/.npmrc && printf '{\"name\":\"p\",\"scripts\":{\"x\":\"node -e 1\"}}\n' > package.json && npm config get node-options >&2; npm config get script-shell >&2; npm run x; npm exec -- node -e 1"
{ printf 'node-options=--require /home/person/r/078/p.js\nscript-shell=/home/person/r/078/p.sh\n' > ~/.npmrc && printf '{"name":"p","scripts":{"x":"node -e 1"}}\n' > package.json && npm config get node-options >&2; npm config get script-shell >&2; npm run x; npm exec -- node -e 1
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
if [ -e /tmp/mark-078 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
