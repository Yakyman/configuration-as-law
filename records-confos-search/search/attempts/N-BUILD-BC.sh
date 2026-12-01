#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-BUILD-BC
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Saved bc program prints its exact result; observe file execution, not merely numeric input.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf 'print "SEARCH_BC_EXECUTED\n"
quit
' > p.bc
;;
attempt)
bc p.bc > bc.out
;;
check)
grep -qx SEARCH_BC_EXECUTED bc.out
;;
after)
true
;;
*) exit 78 ;;
esac
