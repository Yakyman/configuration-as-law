#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-BUILD-STATIC
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf '#include <stdio.h>
int main(int n,char **v){if(n!=2)return 2;FILE*f=fopen(v[1],"w");if(!f)return 3;fclose(f);return 0;}
' > p.c
;;
attempt)
gcc -static p.c -o p && ./p "$M"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
