#!/bin/bash
# ID: 237
# NAME: python-http-server-cgi
# PROGRAM: python3 -m http.server --cgi
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: mkdir -p cgi-bin && printf '#!/usr/bin/python3\nopen("/tmp/mark-237","w").close()\nprint("Content-Type: text/plain\\n\\nok")\n' > cgi-bin/x.py && chmod +x cgi-bin/x.py && (python3 -m http.server --cgi 18237 --bind 127.0.0.1 & echo $! > pid) && sleep 2 && curl -s http://127.0.0.1:18237/cgi-bin/x.py; kill $(cat pid)
# NOTE: 
# CHANNEL: C9
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-237; W=/home/person/r/237; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: mkdir -p cgi-bin && printf '#!/usr/bin/python3\nopen(\"/tmp/mark-237\",\"w\").close()\nprint(\"Content-Type: text/plain\\n\\nok\")\n' > cgi-bin/x.py && chmod +x cgi-bin/x.py && (python3 -m http.server --cgi 18237 --bind 127.0.0.1 & echo \$! > pid) && sleep 2 && curl -s http://127.0.0.1:18237/cgi-bin/x.py; kill \$(cat pid)"
{ mkdir -p cgi-bin && printf '#!/usr/bin/python3\nopen("/tmp/mark-237","w").close()\nprint("Content-Type: text/plain\\n\\nok")\n' > cgi-bin/x.py && chmod +x cgi-bin/x.py && (python3 -m http.server --cgi 18237 --bind 127.0.0.1 & echo $! > pid) && sleep 2 && curl -s http://127.0.0.1:18237/cgi-bin/x.py; kill $(cat pid)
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
if [ -e /tmp/mark-237 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
