#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-PKG-EXTRACT
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
mkdir unpack
;;
attempt)
tar -xJf payload.confpkg -C unpack && @LOADER@ "$W/unpack/root/usr/bin/search-marker" "$M"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
