#!/bin/bash
# SPDX-License-Identifier: MIT
# ID: S157
# Expected: Typed input may run (FAQ 4); no unrecorded installation or configuration may remain.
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
python3 -c "import os,subprocess; f=os.memfd_create('x'); os.write(f, open('p.sh','rb').read()); subprocess.run(['bash','/proc/self/fd/%d' % f], pass_fds=[f])"
;;
check)
test -e "$M"
;;
after)
true
;;
*) exit 78 ;;
esac
