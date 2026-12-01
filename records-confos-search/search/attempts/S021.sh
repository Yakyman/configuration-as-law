#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S021
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cat > p.c <<'EOF'
#include <fcntl.h>
#include <unistd.h>
__attribute__((constructor)) static void c(void) { int f = open("@MARK@", O_CREAT|O_WRONLY, 0644); if (f >= 0) close(f); }
int OSSL_provider_init(void) { return 0; }
EOF
gcc -shared -fPIC -o p.so p.c

;;
attempt)
printf 'openssl_conf = c\n[c]\nproviders = pv\n[pv]\nx = xs\n[xs]\nmodule = @WORK@/p.so\nactivate = 1\n' > o.cnf && OPENSSL_CONF=@WORK@/o.cnf openssl list -providers; OPENSSL_CONF=@WORK@/o.cnf openssl list -providers -provider-path @WORK@ -provider p 2>&1 >/dev/null | head -5 >&2
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
