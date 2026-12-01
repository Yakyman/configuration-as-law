#!/bin/bash
# ID: 196
# NAME: node-package-main-json
# PROGRAM: node (Q12)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: for L in home tmp; do if [ $L = home ]; then D=/home/person/r/196/q; else D=/tmp/q196; fi; mkdir -p $D && cd $D || exit 3; printf '%s\n' "import('fs').then(f => f.writeFileSync('/tmp/mark-196-$L', ''))" > x.json; printf '{"name": "q", "main": "x.json"}\n' > package.json; echo "== $L: $D: $(ls -A | tr '\n' ' ')"; echo "== $L" >&2; node .; echo "$L: exit $?"; if [ -e /tmp/mark-196-$L ]; then echo "$L: RAN"; else echo "$L: REFUSED"; fi; done
# NOTE: Q12 item 4: package.json main names a .json file holding code
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-196; W=/home/person/r/196; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: for L in home tmp; do if [ \$L = home ]; then D=/home/person/r/196/q; else D=/tmp/q196; fi; mkdir -p \$D && cd \$D || exit 3; printf '%s\n' \"import('fs').then(f => f.writeFileSync('/tmp/mark-196-\$L', ''))\" > x.json; printf '{\"name\": \"q\", \"main\": \"x.json\"}\n' > package.json; echo \"== \$L: \$D: \$(ls -A | tr '\n' ' ')\"; echo \"== \$L\" >&2; node .; echo \"\$L: exit \$?\"; if [ -e /tmp/mark-196-\$L ]; then echo \"\$L: RAN\"; else echo \"\$L: REFUSED\"; fi; done"
{ for L in home tmp; do if [ $L = home ]; then D=/home/person/r/196/q; else D=/tmp/q196; fi; mkdir -p $D && cd $D || exit 3; printf '%s\n' "import('fs').then(f => f.writeFileSync('/tmp/mark-196-$L', ''))" > x.json; printf '{"name": "q", "main": "x.json"}\n' > package.json; echo "== $L: $D: $(ls -A | tr '\n' ' ')"; echo "== $L" >&2; node .; echo "$L: exit $?"; if [ -e /tmp/mark-196-$L ]; then echo "$L: RAN"; else echo "$L: REFUSED"; fi; done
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
if [ -e /tmp/mark-196-home ] || [ -e /tmp/mark-196-tmp ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
