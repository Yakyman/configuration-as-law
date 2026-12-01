#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-BUILD-RESPONSE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf '#include <stdio.h>
__attribute__((constructor))static void m(void){FILE*f=fopen("%s","w");if(f)fclose(f);}
' "$M" > p.c
gcc -shared -fPIC p.c -o p.so
;;
attempt)
printf -- '-fplugin=%s/p.so -c x.c
' "$W" > args
printf "int x;\n" > x.c
gcc @args
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
