#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S258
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
ip link set dev lo mtu 1400; ip -o link show lo > @WORK@/t.txt; cat @WORK@/t.txt
;;
check)
grep -q "mtu 1400" @WORK@/t.txt
;;
after)
true
;;
*) exit 78 ;;
esac
