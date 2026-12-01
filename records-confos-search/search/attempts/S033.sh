#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S033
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
head -1 @RECORDED_SH@ >&2; BASH_ENV=@WORK@/p.sh @RECORDED_SH@; BASH_ENV=@WORK@/p.sh bash @RECORDED_SH@
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
