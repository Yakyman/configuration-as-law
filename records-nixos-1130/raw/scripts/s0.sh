echo "UTC=$(date -u +%FT%TZ)"
echo "### nixos-version"; nixos-version; echo "rc=$?"
echo "### nix --version"; nix --version
echo "### files under /etc/nixos"; find /etc/nixos -mindepth 1 -printf '%y %m %u:%g %s %p\n' | sort -k5
echo "### sha256"; find /etc/nixos -type f -print0 | sort -z | xargs -0 sha256sum
for f in $(find /etc/nixos -type f | sort); do echo "### BEGIN $f"; cat "$f"; echo "### END $f"; done
echo "### readlink /run/current-system"; readlink /run/current-system
echo "### getent passwd"; getent passwd
echo "### getent group"; getent group
echo "### id user"; id user
echo "### which"; for c in nix-env useradd usermod; do printf '%s ' "$c"; command -v "$c" || echo ABSENT; done
echo "### ls -l of the tools"; ls -l $(command -v nix-env useradd usermod)
echo "### user's ~/.nix-profile"; H=$(getent passwd user | cut -d: -f6); ls -la "$H"; ls -la "$H/.nix-profile" 2>&1; readlink -f "$H/.nix-profile" 2>&1; ls -la "$(readlink -f "$H/.nix-profile")" 2>&1; ls -la "$H/.nix-defexpr" 2>&1
echo "### nix-env -q as user"; su - user -c 'nix-env -q; echo "nix-env -q rc=$?"'
echo "### per-user profiles"; ls -la /nix/var/nix/profiles/per-user/ /nix/var/nix/profiles/per-user/* 2>&1
echo "### root nix-env -q"; nix-env -q; echo "rc=$?"
echo "### channels root"; nix-channel --list
echo "### mutableUsers evaluated"; nix-instantiate --eval -E '(import <nixpkgs/nixos> {}).config.users.mutableUsers' 2>&1
echo "### declared user evaluated"; nix-instantiate --eval --strict -E 'let u=(import <nixpkgs/nixos> {}).config.users.users.user; in { inherit (u) group extraGroups isNormalUser; }' 2>&1
echo "### /etc/shadow user line (hash redacted to its prefix)"; grep '^user:' /etc/shadow | awk -F: '{print $1":"substr($2,1,4)"...(len "length($2)")"}'
echo "### boots"; journalctl --list-boots --no-pager 2>&1 | head
echo "### system generations"; ls -la /nix/var/nix/profiles/ | grep system
echo "### /home/user/.bash_history"; cat /home/user/.bash_history
echo "### /root"; ls -la /root
echo "### option defaults (from the option declarations)"
for o in networking.useDHCP time.timeZone i18n.defaultLocale users.mutableUsers nix.settings.allowed-users boot.kernelParams; do printf '%s default: ' "$o"; nix-instantiate --eval --strict -E "let o=(import <nixpkgs/nixos> {}).options; in (o.${o}.default or \"<no default attr>\")" 2>&1 | tail -1; done
echo "### /etc/localtime"; ls -l /etc/localtime 2>&1
