#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S049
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
S=$(python3 -c 'import site;print(site.getusersitepackages())'); mkdir -p $S && printf 'import os; open("@MARK@","w").close()\n' > $S/zz049.pth && cd / && python3 -c pass
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
