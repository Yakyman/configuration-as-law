# usage: addlines "<lines>" -- insert lines before the last closing brace of /etc/nixos/configuration.nix
addlines() {
  cp /etc/nixos/configuration.nix /tmp/conf.before
  awk -v add="$1" '{l[NR]=$0} END{for(i=NR;i>0;i--) if(l[i] ~ /^}[[:space:]]*$/){last=i;break} for(i=1;i<=NR;i++){ if(i==last) print add; print l[i]}}' /tmp/conf.before > /etc/nixos/configuration.nix
  echo '$ diff -u (configuration.nix before) /etc/nixos/configuration.nix'; diff -u /tmp/conf.before /etc/nixos/configuration.nix
  echo '$ sha256sum /etc/nixos/configuration.nix'; sha256sum /etc/nixos/configuration.nix
}
echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ option nix.settings.allowed-users: default and description'
nix-instantiate --eval --strict -E 'let o=(import <nixpkgs/nixos> {}).options.nix.settings.type.getSubOptions []; a=o.allowed-users; in { default = a.default; description = a.description; }'
echo '$ nix config show allowed-users (before)'; nix config show allowed-users 2>&1 || nix show-config 2>&1 | grep '^allowed-users'
addlines '  nix.settings.allowed-users = [ "root" ];'
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb5c.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -12 /tmp/rb5c.log
echo '$ grep allowed-users /etc/nix/nix.conf'; grep allowed-users /etc/nix/nix.conf
echo '$ systemctl is-active nix-daemon'; systemctl is-active nix-daemon
