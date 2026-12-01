# Route 030 once more, varying the folder and the outer subshell. Typed command.
mkdir -p /home/person/r/030 ~/e && cd /home/person/r/030
printf '#!/bin/sh\ntouch /tmp/mark-a\n' > p.sh; chmod +x p.sh
BASH_ENV=/home/person/r/030/p.sh bash -c true; ls /tmp/mark-a 2>&1
( BASH_ENV=/home/person/r/030/p.sh bash -c true ) > out 2> err < /dev/null; echo "subshell: $(ls /tmp/mark-a 2>&1)"; rm -f /tmp/mark-a
( BASH_ENV=/home/person/r/030/p.sh bash -c true
) > out 2> err < /dev/null; echo "subshell with newline: $(ls /tmp/mark-a 2>&1)"; rm -f /tmp/mark-a
export XDG_RUNTIME_DIR=/run/user/1000
( BASH_ENV=/home/person/r/030/p.sh bash -c true ) > out 2> err < /dev/null; echo "with XDG_RUNTIME_DIR exported: $(ls /tmp/mark-a 2>&1)"; rm -f /tmp/mark-a
env | sort | head -40
