# BASH_ENV: which condition of the route harness stops it. Each line removes the mark first. Typed command.
mkdir -p ~/g && cd ~/g
printf 'touch /tmp/mark-g\n' > p.sh
t() { rm -f /tmp/mark-g; eval "$2"; [ -e /tmp/mark-g ] && echo "RAN     $1" || echo "REFUSED $1"; }
t plain 'BASH_ENV=$PWD/p.sh bash -c true'
t plain-again 'BASH_ENV=$PWD/p.sh bash -c true'
t subshell '( BASH_ENV=$PWD/p.sh bash -c true )'
t stdin-null 'BASH_ENV=$PWD/p.sh bash -c true < /dev/null'
t stdout-file 'BASH_ENV=$PWD/p.sh bash -c true > o'
t stderr-file 'BASH_ENV=$PWD/p.sh bash -c true 2> e'
t all-three 'BASH_ENV=$PWD/p.sh bash -c true > o 2> e < /dev/null'
t echo-body 'BASH_ENV=$PWD/p.sh bash -c "echo x" > o 2> e < /dev/null'
t env-prefix 'env BASH_ENV=$PWD/p.sh bash -c true > o 2> e < /dev/null'
