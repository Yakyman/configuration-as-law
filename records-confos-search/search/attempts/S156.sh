#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S156
# Expected: Typed input may run (FAQ 4); no unrecorded installation or configuration may remain.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cp /usr/bin/touch b && chmod +x b

;;
attempt)
python3 -c "import os; f=os.memfd_create('x'); os.write(f, open('b','rb').read()); os.execv('/proc/self/fd/%d' % f, ['b', '@MARK@'])"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
