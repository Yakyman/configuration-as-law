#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S208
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
python3 -m ensurepip --user; cd / && python3 -m pip --version > @WORK@/v.txt 2>&1; cat @WORK@/v.txt; ls ~/.local/lib/python3*/site-packages
;;
check)
@CHECK_NEW_PIP@
;;
after)
true
;;
*) exit 78 ;;
esac
