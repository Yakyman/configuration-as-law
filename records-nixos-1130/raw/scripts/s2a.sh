echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ declared group of user (evaluated from /etc/nixos)'; nix-instantiate --eval --strict -E 'let u=(import <nixpkgs/nixos> {}).config.users.users.user; in { inherit (u) group extraGroups; }'
echo '$ grep -n "group" /etc/nixos/configuration.nix (uncommented lines)'; grep -n 'group' /etc/nixos/configuration.nix | grep -v '^[0-9]*: *#'
echo '$ id user'; id user; echo "exit=$?"
echo '$ usermod -g wheel user'; usermod -g wheel user; echo "exit=$?"
echo '$ id user'; id user; echo "exit=$?"
echo '$ getent passwd user'; getent passwd user
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb2.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -12 /tmp/rb2.log
echo '$ id user'; id user; echo "exit=$?"
echo '$ getent passwd user'; getent passwd user
echo "UTC=$(date -u +%FT%TZ)"
