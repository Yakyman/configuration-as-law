#!/usr/bin/env bash
set -euo pipefail
out=/run/install-output
exec >"$out/install-transcript.txt" 2>&1
trap 'rc=$?; echo "install_exit=$rc"; sync' EXIT
set -x
date -u +%FT%TZ
parted -s /dev/vda -- mklabel msdos mkpart primary ext4 1MiB 100% set 1 boot on
mkfs.ext4 -F -L nixos /dev/vda1
udevadm settle
mount /dev/vda1 /mnt
nixos-generate-config --root /mnt
cp /mnt/etc/nixos/configuration.nix "$out/generated-configuration.nix"
cp /mnt/etc/nixos/hardware-configuration.nix "$out/generated-hardware-configuration.nix"
sha256sum /mnt/etc/nixos/*.nix
# insert the additions before the last closing brace of the generated file
awk -v add="$(cat /run/install-input/additions.nix)" '{l[NR]=$0} END{for(i=NR;i>0;i--) if(l[i] ~ /^}[[:space:]]*$/){last=i;break} for(i=1;i<=NR;i++){ if(i==last) print add; print l[i]}}' "$out/generated-configuration.nix" > /mnt/etc/nixos/configuration.nix
diff -u "$out/generated-configuration.nix" /mnt/etc/nixos/configuration.nix || true
cp /mnt/etc/nixos/configuration.nix "$out/final-configuration.nix"
sha256sum /mnt/etc/nixos/*.nix
nixos-install --no-root-passwd
date -u +%FT%TZ
