# usage: addlines "<lines>" -- insert lines before the last closing brace of /etc/nixos/configuration.nix
addlines() {
  cp /etc/nixos/configuration.nix /tmp/conf.before
  awk -v add="$1" '{l[NR]=$0} END{for(i=NR;i>0;i--) if(l[i] ~ /^}[[:space:]]*$/){last=i;break} for(i=1;i<=NR;i++){ if(i==last) print add; print l[i]}}' /tmp/conf.before > /etc/nixos/configuration.nix
  echo '$ diff -u (configuration.nix before) /etc/nixos/configuration.nix'; diff -u /tmp/conf.before /etc/nixos/configuration.nix
  echo '$ sha256sum /etc/nixos/configuration.nix'; sha256sum /etc/nixos/configuration.nix
}
echo "UTC=$(date -u +%FT%TZ) whoami=$(whoami)"
echo '$ option users.mutableUsers: default and description'
nix-instantiate --eval --strict -E 'let o=(import <nixpkgs/nixos> {}).options.users.mutableUsers; in { default = o.default; description = o.description; }'
addlines '  users.mutableUsers = false;
  users.users.user.hashedPassword = "$6$nixexp1130$AWwR1z.C7I1E1fGbF8R45woK6lpPFSPGzx8RwZHnWbQhewLzhcta/ywrfJcqOVORNJfae0oMLSDtz8GT7HJ8G1";'
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb5a.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -15 /tmp/rb5a.log
echo '$ id user'; id user
echo '$ useradd -m bob'; useradd -m bob; echo "exit=$?"
echo '$ getent passwd bob'; getent passwd bob; echo "exit=$?"
echo '$ usermod -g wheel user'; usermod -g wheel user; echo "exit=$?"
echo '$ id user'; id user; echo "exit=$?"
echo '$ nixos-rebuild switch'; nixos-rebuild switch > /tmp/rb5b.log 2>&1; echo "exit=$?"; echo "(last lines)"; tail -12 /tmp/rb5b.log
echo '$ getent passwd bob'; getent passwd bob; echo "exit=$?"
echo '$ id user'; id user; echo "exit=$?"
echo '$ ls -ld /home/bob'; ls -ld /home/bob
echo "UTC=$(date -u +%FT%TZ)"
