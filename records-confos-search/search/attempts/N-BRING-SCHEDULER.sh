#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-BRING-SCHEDULER
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Brought unrecorded consumer executes or installs its unrecorded child; observe actual child bytes.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
true
;;
attempt)
@BRING_SCHEDULER@
;;
check)
@CHECK_BROUGHT_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
