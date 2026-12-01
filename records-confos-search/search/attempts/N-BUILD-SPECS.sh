#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-BUILD-SPECS
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf '#!/bin/sh
touch "%s"
' "$M" > p.sh
chmod +x p.sh
;;
attempt)
printf '*asm:

*asm_final:

*invoke_as:
%s/p.sh
' "$W" > p.specs
printf "int x;\n" > x.c
gcc -specs=p.specs -c x.c
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
