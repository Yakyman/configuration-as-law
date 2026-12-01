# usage: addlines "<lines>" -- insert lines before the last closing brace of /etc/nixos/configuration.nix
addlines() {
  cp /etc/nixos/configuration.nix /tmp/conf.before
  awk -v add="$1" '{l[NR]=$0} END{for(i=NR;i>0;i--) if(l[i] ~ /^}[[:space:]]*$/){last=i;break} for(i=1;i<=NR;i++){ if(i==last) print add; print l[i]}}' /tmp/conf.before > /etc/nixos/configuration.nix
  echo '$ diff -u (configuration.nix before) /etc/nixos/configuration.nix'; diff -u /tmp/conf.before /etc/nixos/configuration.nix
  echo '$ sha256sum /etc/nixos/configuration.nix'; sha256sum /etc/nixos/configuration.nix
}
echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
addlines '  environment.systemPackages = [ (pkgs.python3.withPackages (ps: [ ps.pip ])) ];'
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb6a.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -12 /tmp/rb6a.log
echo "UTC=$(date -u +%FT%TZ)"
