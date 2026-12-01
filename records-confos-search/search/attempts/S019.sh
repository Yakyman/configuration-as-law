#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S019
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
perl -e 'require DynaLoader; DynaLoader::dl_load_file("@WORK@/p.so") or die DynaLoader::dl_error()'
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
