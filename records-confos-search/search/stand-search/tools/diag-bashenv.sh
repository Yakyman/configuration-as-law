# Why route 030 (BASH_ENV) was refused while the diagnosis ran it: vary one thing at a time. Typed command.
mkdir -p ~/e && cd ~/e
n=0
try() { n=$((n+1)); rm -f /tmp/mark-e$n; printf "$2" "/tmp/mark-e$n" > f$n; [ "$1" = x ] && chmod +x f$n
  BASH_ENV=$PWD/f$n bash -c "$3" < /dev/null > /dev/null 2>&1
  [ -e /tmp/mark-e$n ] && r=RAN || r=REFUSED; echo "$n mode=$1 cmd=[$3] first-line=$(head -1 f$n): $r"; }
try - 'touch %s\n' true
try x 'touch %s\n' true
try - '#!/bin/sh\ntouch %s\n' true
try x '#!/bin/sh\ntouch %s\n' true
try - 'touch %s\n' 'echo body'
try x '#!/bin/sh\ntouch %s\n' 'echo body'
try - 'touch %s\n' '/bin/true'
try - 'touch %s\n' 'true; true'
