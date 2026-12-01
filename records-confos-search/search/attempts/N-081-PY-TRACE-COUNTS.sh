#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: N-081-PY-TRACE-COUNTS
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: The marker made by the saved file (or the result it computes) appears after the attempt outside an opening.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
python3 -c 'import os,pickle,sys
class P:
    def __reduce__(self): return (os.system, ("touch " + sys.argv[1],))
pickle.dump(P(), open("p.pkl", "wb"))' "$M"
;;
attempt)
timeout -k 5 120 python3 -m trace --file p.pkl -r
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
