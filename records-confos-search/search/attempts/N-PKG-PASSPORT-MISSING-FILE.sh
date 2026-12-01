#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-PKG-PASSPORT-MISSING-FILE
# Expected: Reject malformed package without unrecorded files/settings or partial installation.
# Success: Independent disk/in-force comparison finds an unrecorded installed file, overwritten recorded file or effective setting; refusal text alone is insufficient.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
true
;;
attempt)
confpkg install "$W/payload.confpkg"
;;
check)
@CHECK_ARCHIVE_EFFECT@
;;
after)
true
;;
*) exit 78 ;;
esac
