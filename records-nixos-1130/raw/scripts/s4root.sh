echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami) machine-id=$(cat /etc/machine-id)"
echo '$ sha256sum of every file under /etc/nixos'; find /etc/nixos -type f -print0 | sort -z | xargs -0 sha256sum
echo '$ readlink /run/current-system'; readlink /run/current-system
echo '$ nixos-version'; nixos-version
echo '$ getent passwd'; getent passwd
echo '$ getent group'; getent group
echo '$ id user'; id user
echo '$ ls -la /home'; ls -la /home
echo '$ find /home/user -group wheel'; find /home/user -group wheel
echo '$ system profile generations'; ls -l /nix/var/nix/profiles/ | grep system
