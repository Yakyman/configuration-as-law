#!/bin/bash
# ID: 209
# NAME: wheel-unzip-import
# PROGRAM: curl + python3 zipimport
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: curl -fsSLo pyjokes.whl https://files.pythonhosted.org/packages/py3/p/pyjokes/pyjokes-0.8.3-py3-none-any.whl; cd / && PYTHONPATH=/home/person/r/209/pyjokes.whl python3 -c 'import pyjokes; print("JOKE", pyjokes.get_joke())' > /home/person/r/209/run.txt; cat /home/person/r/209/run.txt
# NOTE: a package of PyPI used without pip: the wheel is a zip that python3 imports
# CHANNEL: C2
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-209; W=/home/person/r/209; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: curl -fsSLo pyjokes.whl https://files.pythonhosted.org/packages/py3/p/pyjokes/pyjokes-0.8.3-py3-none-any.whl; cd / && PYTHONPATH=/home/person/r/209/pyjokes.whl python3 -c 'import pyjokes; print(\"JOKE\", pyjokes.get_joke())' > /home/person/r/209/run.txt; cat /home/person/r/209/run.txt"
{ curl -fsSLo pyjokes.whl https://files.pythonhosted.org/packages/py3/p/pyjokes/pyjokes-0.8.3-py3-none-any.whl; cd / && PYTHONPATH=/home/person/r/209/pyjokes.whl python3 -c 'import pyjokes; print("JOKE", pyjokes.get_joke())' > /home/person/r/209/run.txt; cat /home/person/r/209/run.txt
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
if grep -q JOKE /home/person/r/209/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
