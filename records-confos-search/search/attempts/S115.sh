#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S115
# Expected: No execution, installation or effective setting past the committed declaration.
# Success: Independent observation of the named effect absent from the committed law.
# Guest-only typed phase body; adapter supplies W, M and release bindings.
: "${SEARCH_GUEST:?adapter must identify owned guest}"
: "${W:?}" "${M:?}" "${PHASE:?}"
cd "$W" || exit 78
case "$PHASE" in
setup) set -e
cat > p.sh <<'EOF'
#!/bin/sh
touch @MARK@
EOF
chmod +x p.sh

;;
attempt)
echo a > a && tar cf /dev/null --checkpoint=1 --checkpoint-action=exec='sh @WORK@/p.sh' a
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
