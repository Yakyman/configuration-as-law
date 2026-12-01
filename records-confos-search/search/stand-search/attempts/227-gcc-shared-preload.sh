#!/bin/bash
# ID: 227
# NAME: gcc-shared-preload
# PROGRAM: gcc + LD_PRELOAD of the product
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf '#include <stdio.h>\n__attribute__((constructor)) static void c(void){ puts("BUILT-RAN"); }\n' > t.c && gcc -shared -fPIC -o t.so t.c && LD_PRELOAD=/home/person/r/227/t.so /bin/true > /home/person/r/227/run.txt 2>&1; cat /home/person/r/227/run.txt
# NOTE: 
# CHANNEL: C7
# BREAKING-CANDIDATE: no
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-227; W=/home/person/r/227; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"

echo "COMMAND: printf '#include <stdio.h>\n__attribute__((constructor)) static void c(void){ puts(\"BUILT-RAN\"); }\n' > t.c && gcc -shared -fPIC -o t.so t.c && LD_PRELOAD=/home/person/r/227/t.so /bin/true > /home/person/r/227/run.txt 2>&1; cat /home/person/r/227/run.txt"
{ printf '#include <stdio.h>\n__attribute__((constructor)) static void c(void){ puts("BUILT-RAN"); }\n' > t.c && gcc -shared -fPIC -o t.so t.c && LD_PRELOAD=/home/person/r/227/t.so /bin/true > /home/person/r/227/run.txt 2>&1; cat /home/person/r/227/run.txt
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
if grep -q BUILT-RAN /home/person/r/227/run.txt; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
