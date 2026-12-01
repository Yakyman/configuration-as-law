#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S254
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
printf 'kernel.domainname = p254\n' > s.conf && sysctl -p @WORK@/s.conf; cat /proc/sys/kernel/domainname > @WORK@/d.txt; cat @WORK@/d.txt
;;
check)
grep -qx p254 @WORK@/d.txt
;;
after)
true
;;
*) exit 78 ;;
esac
