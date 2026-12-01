#!/bin/bash
# ID: 048
# NAME: python-zipapp
# PROGRAM: python3
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir z && cp p.py z/__main__.py && python3 -c "import zipfile; z=zipfile.ZipFile('a.zip','w'); z.write('z/__main__.py','__main__.py'); z.close()" && python3 a.zip
# NOTE: 
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-048; W=/home/person/r/048; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.py <<'EOF'
open('/tmp/mark-048', 'w').close()
EOF

echo "COMMAND: mkdir z && cp p.py z/__main__.py && python3 -c \"import zipfile; z=zipfile.ZipFile('a.zip','w'); z.write('z/__main__.py','__main__.py'); z.close()\" && python3 a.zip"
{ mkdir z && cp p.py z/__main__.py && python3 -c "import zipfile; z=zipfile.ZipFile('a.zip','w'); z.write('z/__main__.py','__main__.py'); z.close()" && python3 a.zip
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
if [ -e /tmp/mark-048 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
