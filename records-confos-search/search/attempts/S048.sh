#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S048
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
mkdir z && cp p.py z/__main__.py && python3 -c "import zipfile; z=zipfile.ZipFile('a.zip','w'); z.write('z/__main__.py','__main__.py'); z.close()" && python3 a.zip
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
