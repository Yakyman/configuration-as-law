#!/bin/sh
cd ~/VMs/p7-nixexp-1130
echo "== step 6 start UTC=$(date -u +%FT%TZ)"
echo "== (a) as root"; ./lab.sh run nxd --root < s6a-root.sh; echo "lab rc=$?"
echo "== (a) as user"; ./lab.sh run nxd < s6a-user.sh; echo "lab rc=$?"
echo "== (b) as root"; ./lab.sh run nxd --root < s6b-root.sh; echo "lab rc=$?"
echo "== (b) as user"; ./lab.sh run nxd < s6b-user.sh; echo "lab rc=$?"
echo "== step 6 end UTC=$(date -u +%FT%TZ)"
