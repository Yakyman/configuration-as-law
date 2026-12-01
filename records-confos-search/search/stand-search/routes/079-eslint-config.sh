#!/bin/bash
# ID: 079
# NAME: eslint-config
# PROGRAM: eslint (.eslintrc.js)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: cp p.js .eslintrc.js && echo 'module.exports = {};' >> .eslintrc.js && echo 'x;' > t.js && eslint t.js
# NOTE: ESLint 6 of this release reads .eslintrc.js, a JavaScript file
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-079; W=/home/person/r/079; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.js <<'EOF'
require('fs').writeFileSync('/tmp/mark-079', '')
EOF

echo "COMMAND: cp p.js .eslintrc.js && echo 'module.exports = {};' >> .eslintrc.js && echo 'x;' > t.js && eslint t.js"
{ cp p.js .eslintrc.js && echo 'module.exports = {};' >> .eslintrc.js && echo 'x;' > t.js && eslint t.js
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
if [ -e /tmp/mark-079 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
