#!/bin/bash
# Server side: run one route script with `set -x` on a fresh overlay and show the guest's /tmp afterwards.
#   tools/trace-route.sh RDIR ROUTE_SCRIPT
set -u
cd "$(dirname "$0")/.."
R=$1; F=$2
tools/vm.sh start "$R" trace > /dev/null
body="PHASE=try
set -x
$(cat "$F")
set +x
echo '== /tmp after the route'; ls -la /tmp"
tools/vm.sh ssh "$R" trace "$body" 2>&1 | tail -60
tools/vm.sh stop "$R" trace > /dev/null
