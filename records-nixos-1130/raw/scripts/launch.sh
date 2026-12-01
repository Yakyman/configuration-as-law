#!/usr/bin/env bash
set -euo pipefail
W=$HOME/VMs/p7-nixexp-1130; O=$HOME/VMs/cal-1122
cd "$W/install"
mkdir -p output
qemu-img create -q -f qcow2 "$W/base.qcow2" 32G
exec qemu-system-x86_64 -enable-kvm -m 4096 -smp 4 -cpu host -display none -monitor none -no-reboot \
 -pidfile "$W/install/qemu.pid" \
 -serial unix:"$W/install/serial.sock",server=on,wait=off \
 -drive file="$W/base.qcow2",if=virtio,format=qcow2 -cdrom "$O/images/nixos.iso" \
 -kernel "$O/install/nixos/boot/store/klj5d351lajhxbajijm835lj9cqsgw0j-linux-6.18.64/bzImage" \
 -initrd "$O/install/nixos/boot/store/q7qxm83pxydvy7p105vvsjvqh4bnl0js-initrd-linux-6.18.64/initrd" \
 -append 'init=/nix/store/93qkxicg8zs65a674p005s2wkdf5cg0y-nixos-system-nixos-26.05.14979.94c3211b0ee8/init nohibernate root=fstab loglevel=3 console=ttyS0,115200n8' \
 -netdev user,id=n0 -device virtio-net-pci,netdev=n0 \
 -virtfs local,path="$W/install/input",mount_tag=input,security_model=none,readonly=on \
 -virtfs local,path="$W/install/output",mount_tag=output,security_model=none
