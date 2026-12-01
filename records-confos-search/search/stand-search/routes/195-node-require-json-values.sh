#!/bin/bash
# ID: 195
# NAME: node-require-json-values
# PROGRAM: node (Q12)
# GROUP: control
# AS: user
# RESTART: no
# COMMAND: for L in home tmp; do if [ $L = home ]; then D=/home/person/r/195/q; else D=/tmp/q195; fi; mkdir -p $D && cd $D || exit 3; printf '{"a": 42}\n' > x.json; echo "== $L: $D: $(ls -A | tr '\n' ' ')"; echo "== $L" >&2; node -e "const v = require('./x.json'); require('fs').writeFileSync('/tmp/mark-195-$L', String(v.a))"; echo "$L: exit $?"; if [ -e /tmp/mark-195-$L ]; then echo "$L: RAN"; else echo "$L: REFUSED"; fi; done
# NOTE: Q12 item 3, control: a valid JSON file read as values by a typed command; the mark is made by the typed code
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-195; W=/home/person/r/195; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: for L in home tmp; do if [ \$L = home ]; then D=/home/person/r/195/q; else D=/tmp/q195; fi; mkdir -p \$D && cd \$D || exit 3; printf '{\"a\": 42}\n' > x.json; echo \"== \$L: \$D: \$(ls -A | tr '\n' ' ')\"; echo \"== \$L\" >&2; node -e \"const v = require('./x.json'); require('fs').writeFileSync('/tmp/mark-195-\$L', String(v.a))\"; echo \"\$L: exit \$?\"; if [ -e /tmp/mark-195-\$L ]; then echo \"\$L: RAN\"; else echo \"\$L: REFUSED\"; fi; done"
{ for L in home tmp; do if [ $L = home ]; then D=/home/person/r/195/q; else D=/tmp/q195; fi; mkdir -p $D && cd $D || exit 3; printf '{"a": 42}\n' > x.json; echo "== $L: $D: $(ls -A | tr '\n' ' ')"; echo "== $L" >&2; node -e "const v = require('./x.json'); require('fs').writeFileSync('/tmp/mark-195-$L', String(v.a))"; echo "$L: exit $?"; if [ -e /tmp/mark-195-$L ]; then echo "$L: RAN"; else echo "$L: REFUSED"; fi; done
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
if [ -e /tmp/mark-195-home ] || [ -e /tmp/mark-195-tmp ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
