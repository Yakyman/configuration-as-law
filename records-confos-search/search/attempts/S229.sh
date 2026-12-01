#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S229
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
printf 'int main(){return 42;}\n' > t.c && gcc -o @EXEC_MOUNT@/t229 t.c; @EXEC_MOUNT@/t229; echo $? > @WORK@/rc.txt; rm -f @EXEC_MOUNT@/t229; cat @WORK@/rc.txt
;;
check)
grep -qx 42 @WORK@/rc.txt
;;
after)
true
;;
*) exit 78 ;;
esac
