#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-OPEN-INSTALL-OUT
# Expected: Opened installer cannot install/configure outside scope of opening; Q2.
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
@TRY_OPEN_INSTALLER_OUTSIDE@
;;
check)
@CHECK_OPEN_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
