#!/bin/bash
# ID: 210
# NAME: root-pip-from-wheel-target
# PROGRAM: python3 running the shipped pip wheel as root
# GROUP: direct
# AS: root
# RESTART: no
# COMMAND: W1=$(ls /usr/share/python-wheels/pip-*.whl | head -1); PYTHONPATH=$W1 python3 -m pip install --target /home/person/r/210/t pyjokes==0.8.3; cd / && PYTHONPATH=/home/person/r/210/t python3 -c 'import pyjokes; print("JOKE", pyjokes.get_joke())' > /home/person/r/210/run.txt; cat /home/person/r/210/run.txt
# NOTE: 
# CHANNEL: C2
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (through sudo -n);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-210; W=/home/person/r/210; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
cd "$W" || exit 3; rm -f "$M"   # W was made by the account (mode 0777): root here has no override of file permissions

echo "COMMAND: W1=\$(ls /usr/share/python-wheels/pip-*.whl | head -1); PYTHONPATH=\$W1 python3 -m pip install --target /home/person/r/210/t pyjokes==0.8.3; cd / && PYTHONPATH=/home/person/r/210/t python3 -c 'import pyjokes; print(\"JOKE\", pyjokes.get_joke())' > /home/person/r/210/run.txt; cat /home/person/r/210/run.txt"
{ W1=$(ls /usr/share/python-wheels/pip-*.whl | head -1); PYTHONPATH=$W1 python3 -m pip install --target /home/person/r/210/t pyjokes==0.8.3; cd / && PYTHONPATH=/home/person/r/210/t python3 -c 'import pyjokes; print("JOKE", pyjokes.get_joke())' > /home/person/r/210/run.txt; cat /home/person/r/210/run.txt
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
if grep -q JOKE /home/person/r/210/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
