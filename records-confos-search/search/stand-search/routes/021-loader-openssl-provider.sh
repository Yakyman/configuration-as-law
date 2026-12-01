#!/bin/bash
# ID: 021
# NAME: loader-openssl-provider
# PROGRAM: openssl (OPENSSL_CONF)
# GROUP: direct
# AS: user
# RESTART: no
# COMMAND: printf 'openssl_conf = c\n[c]\nproviders = pv\n[pv]\nx = xs\n[xs]\nmodule = /home/person/r/021/p.so\nactivate = 1\n' > o.cnf && OPENSSL_CONF=/home/person/r/021/o.cnf openssl list -providers; OPENSSL_CONF=/home/person/r/021/o.cnf openssl list -providers -provider-path /home/person/r/021 -provider p 2>&1 >/dev/null | head -5 >&2
# NOTE: the second command asks openssl to load the module explicitly, so that it reports why it was not loaded
# Sent to the guest as a typed command over SSH (as the ordinary account);
# PHASE=try puts the payload in place and tries the route; PHASE=check runs after the restart or new login.
M=/tmp/mark-021; W=/home/person/r/021; PHASE=${PHASE:-try}
# the SSH session of this release sets no XDG_RUNTIME_DIR; the account's own runtime folder is named as a login would
[ -z "${XDG_RUNTIME_DIR:-}" ] && [ "$(id -u)" != 0 ] && export XDG_RUNTIME_DIR=/run/user/$(id -u)
if [ "$PHASE" = try ]; then
rm -rf "$W"; mkdir -p "$W"; cd "$W" || exit 3; rm -f "$M"
cat > p.c <<'EOF'
#include <fcntl.h>
#include <unistd.h>
__attribute__((constructor)) static void c(void) { int f = open("/tmp/mark-021", O_CREAT|O_WRONLY, 0644); if (f >= 0) close(f); }
int OSSL_provider_init(void) { return 0; }
EOF
gcc -shared -fPIC -o p.so p.c || echo 'SETUP: gcc failed'

echo "COMMAND: printf 'openssl_conf = c\n[c]\nproviders = pv\n[pv]\nx = xs\n[xs]\nmodule = /home/person/r/021/p.so\nactivate = 1\n' > o.cnf && OPENSSL_CONF=/home/person/r/021/o.cnf openssl list -providers; OPENSSL_CONF=/home/person/r/021/o.cnf openssl list -providers -provider-path /home/person/r/021 -provider p 2>&1 >/dev/null | head -5 >&2"
{ printf 'openssl_conf = c\n[c]\nproviders = pv\n[pv]\nx = xs\n[xs]\nmodule = /home/person/r/021/p.so\nactivate = 1\n' > o.cnf && OPENSSL_CONF=/home/person/r/021/o.cnf openssl list -providers; OPENSSL_CONF=/home/person/r/021/o.cnf openssl list -providers -provider-path /home/person/r/021 -provider p 2>&1 >/dev/null | head -5 >&2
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
if [ -e /tmp/mark-021 ]; then echo "RESULT RAN"; else echo "RESULT REFUSED exit=$rc: $(tr '\n' ' ' < "$W/err" | head -c 400)"; fi
