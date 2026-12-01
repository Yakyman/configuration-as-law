#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S053
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cat > p.py <<'EOF'
open('@MARK@', 'w').close()
EOF

;;
attempt)
mkdir -p h/cowsay && cp p.py h/cowsay/__init__.py && cd / && PYTHONPATH=@WORK@/h @RECORDED_PY_ENTRY@
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
