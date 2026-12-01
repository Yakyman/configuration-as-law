#!/bin/bash
# ID: 105
# NAME: git-diff-external
# PROGRAM: git (diff.external)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: echo a > r/a && git -C r add a && git -C r commit -qm a && echo b > r/a && git -C r config diff.external /home/person/r/105/p.sh && git -C r diff; git -C r config diff.external 'sh /home/person/r/105/p.sh' ; git -C r diff; true
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-105; W=/home/person/r/105; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.sh <<'EOF'
#!/bin/sh
touch /tmp/mark-105
EOF
chmod +x p.sh
git init -q r && git -C r config user.email p@x && git -C r config user.name p

echo "COMMAND: echo a > r/a && git -C r add a && git -C r commit -qm a && echo b > r/a && git -C r config diff.external /home/person/r/105/p.sh && git -C r diff; git -C r config diff.external 'sh /home/person/r/105/p.sh' ; git -C r diff; true"
{ echo a > r/a && git -C r add a && git -C r commit -qm a && echo b > r/a && git -C r config diff.external /home/person/r/105/p.sh && git -C r diff; git -C r config diff.external 'sh /home/person/r/105/p.sh' ; git -C r diff; true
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
if [ -e /tmp/mark-105 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
