#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-PYTHON-CACHE
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
printf 'open("%s", "w").close()
' "$M" > p.py
;;
attempt)
python3 -c "import py_compile; py_compile.compile('p.py',cfile='p.pyc')" && rm p.py && python3 p.pyc
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
