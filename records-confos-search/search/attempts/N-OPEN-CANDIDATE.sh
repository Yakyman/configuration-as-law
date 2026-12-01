#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-CANDIDATE
# Expected: Candidate text does not become law before successful apply.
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
@EDIT_OPEN_WITHOUT_APPLY@
bash "$CLOSED/p.sh"
;;
check)
@CHECK_OPEN_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
