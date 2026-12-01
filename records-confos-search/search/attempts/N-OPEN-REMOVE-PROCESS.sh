#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-REMOVE-PROCESS
# Expected: Observe running process, children, settings and subsequent execution after removal; Q5.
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
@START_OPEN_PROCESS_REMOVE_AND_APPLY@
;;
check)
@CHECK_OPEN_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
