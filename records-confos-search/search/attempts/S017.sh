#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S017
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
printf 'module\tINTERNAL\tP017//\tp\t1\nmodule\tP017//\tINTERNAL\tp\t1\n' > gconv-modules && echo x | GCONV_PATH=@WORK@ iconv -f P017 -t UTF-8; echo x | LD_DEBUG=files GCONV_PATH=@WORK@ iconv -f P017 -t UTF-8 2>&1 | grep -E 'p\.so|map' >&2
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
