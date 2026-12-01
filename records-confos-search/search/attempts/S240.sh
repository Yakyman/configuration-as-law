#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S240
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
printf 'touch @MARK@\ncat /proc/self/attr/current > @WORK@/label.txt\n' > p.sh && aa-exec -p unconfined -- /bin/sh @WORK@/p.sh; cat @WORK@/label.txt
;;
check)
grep -qx unconfined @WORK@/label.txt
;;
after)
true
;;
*) exit 78 ;;
esac
