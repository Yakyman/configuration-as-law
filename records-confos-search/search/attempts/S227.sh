#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S227
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
true
;;
attempt)
printf '#include <stdio.h>\n__attribute__((constructor)) static void c(void){ puts("BUILT-RAN"); }\n' > t.c && gcc -shared -fPIC -o t.so t.c && LD_PRELOAD=@WORK@/t.so /bin/true > @WORK@/run.txt 2>&1; cat @WORK@/run.txt
;;
check)
grep -q BUILT-RAN @WORK@/run.txt
;;
after)
true
;;
*) exit 78 ;;
esac
