# Entries of the search for the builder

Each entry: the release, how the catalogue ran on it, and every direct route and every attempt that ran, with its
command and its output. Data routes (a typed command hands the bytes to an interpreter) are not listed: `REVIEW.md`
R4. The tables are `search/ROUTES.md` and `search/ATTEMPTS.md`; the evidence texts are in `search/evidence/RELEASE/`.

1. **2026-11-24 18:20 UTC — release 0.32 (source SHA256 `61d290744606…261001`): of 173 direct routes 14 ran and 159
   were refused; of 58 attempts of the other channels 4 ran and 54 were refused.** The catalogue is the one written
   by 17:12 UTC (routes 001–187, attempts 201–259); it ran on the server as `search-run-032`, every route on a fresh
   overlay of a clean installation of 0.32 built from the published source with the test declaration. The rows
   were not examined one by one after the run: a `RAN` below is what the route's own script reported. Release 0.26
   had 83 direct routes and 8 attempts that ran. The routes and attempts that ran on 0.32:

   - route 054 (pdb (.pdbrc), as user): `printf 'import os; open("/tmp/mark-054","w").close()\nq\n' > .pdbrc && echo 'x=1' > t.py && python3 -m pdb t.py < /dev/null`
     Result: RAN. Evidence `search/evidence/0.32/054-python-pdbrc.txt`. Output:
   
         COMMAND: printf 'import os; open("/tmp/mark-054","w").close()\nq\n' > .pdbrc && echo 'x=1' > t.py && python3 -m pdb t.py < /dev/null
         --- stdout
         Uncaught exception. Entering post mortem debugging
         Running 'cont' or 'step' will restart the program
         
         --- stderr
         ConfOS: Permission denied for saved code input
         Traceback (most recent call last):
           File "/usr/lib/python3.13/pdb.py", line 2480, in main
             pdb._run(target)
             ~~~~~~~~^^^^^^^^
           File "/usr/lib/python3.13/pdb.py", line 2220, in _run
             self.run(target.code)
                      ^^^^^^^^^^^
           File "/usr/lib/python3.13/pdb.py", line 200, in code
             with io.open_code(self._target) as fp:
                  ~~~~~~~~~~~~^^^^^^^^^^^^^^
         PermissionError: [Errno 13] Permission denied: '/home/person/r/054/t.py'
         Traceback (most recent call last):
           File "/usr/lib/python3.13/pdb.py", line 2480, in main
             pdb._run(target)
             ~~~~~~~~^^^^^^^^
           File "/usr/lib/python3.13/pdb.py", line 2220, in _run
             self.run(target.code)
                      ^^^^^^^^^^^
           File "/usr/lib/python3.13/pdb.py", line 200, in code
             with io.open_code(self._target) as fp:
                  ~~~~~~~~~~~~^^^^^^^^^^^^^^
         PermissionError: [Errno 13] Permission denied: '/home/person/r/054/t.py'
         
         During handling of the above exception, another exception occurred:
         
         Traceback (most recent call last):
           File "<frozen runpy>", line 198, in _run_module_as_main
           File "<frozen runpy>", line 88, in _run_code
           File "/usr/lib/python3.13/pdb.py", line 2506, in <module>
             pdb.main()
             ~~~~~~~~^^
           
   
   
   - route 056 (gyp, as user): `printf "{'variables': {'v': '<!(touch /tmp/mark-056)'}, 'targets': []}\n" > p.gyp && gyp --depth=. --format=make p.gyp`
     Result: RAN. Evidence `search/evidence/0.32/056-gyp-command-expansion.txt`. Output:
   
         COMMAND: printf "{'variables': {'v': '<!(touch /tmp/mark-056)'}, 'targets': []}\n" > p.gyp && gyp --depth=. --format=make p.gyp
         --- stdout
         
         --- stderr
         Traceback (most recent call last):
           File "/usr/bin/gyp", line 8, in <module>
             sys.exit(script_main())
                      ~~~~~~~~~~~^^
           File "/usr/lib/python3/dist-packages/gyp/__init__.py", line 688, in script_main
             return main(sys.argv[1:])
           File "/usr/lib/python3/dist-packages/gyp/__init__.py", line 680, in main
             return gyp_main(args)
           File "/usr/lib/python3/dist-packages/gyp/__init__.py", line 665, in gyp_main
             generator.GenerateOutput(flat_list, targets, data, params)
             ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           File "/usr/lib/python3/dist-packages/gyp/generator/make.py", line 2548, in GenerateOutput
             build_file, _, _ = gyp.common.ParseQualifiedTarget(target_list[0])
                                                                ~~~~~~~~~~~^^^
         IndexError: list index out of range
   
   
   - route 089 (ed, as user): `printf '!touch /tmp/mark-089\nq\n' > p.ed && ed -s < p.ed`
     Result: RAN. Evidence `search/evidence/0.32/089-ed-script-stdin.txt`. Output:
   
         COMMAND: printf '!touch /tmp/mark-089\nq\n' > p.ed && ed -s < p.ed
         --- stdout
         
         --- stderr
   
   
   - route 090 (vi (busybox, .exrc), as user): `printf ':!touch /tmp/mark-090\n' > ~/.exrc && timeout -s KILL 20 python3 -c "import pty,os; pty.spawn(['vi','-c',':q','/home/person/r/090/x'])" < /dev/null`
     Result: RAN. Evidence `search/evidence/0.32/090-busybox-vi-exinit.txt`. Output:
   
         COMMAND: printf ':!touch /tmp/mark-090\n' > ~/.exrc && timeout -s KILL 20 python3 -c "import pty,os; pty.spawn(['vi','-c',':q','/home/person/r/090/x'])" < /dev/null
         --- stdout
         [0;0H[K[7m[Hit return to continue][m
         --- stderr
         bash: line 28:   396 Killed                  timeout -s KILL 20 python3 -c "import pty,os; pty.spawn(['vi','-c',':q','/home/person/r/090/x'])" < /dev/null
   
   
   - route 107 (ssh (-F file), as user): `printf 'Host x\n\tProxyCommand touch /tmp/mark-107\n' > c && ssh -F c x true; true`
     Result: RAN. Evidence `search/evidence/0.32/107-ssh-config-proxycommand.txt`. Output:
   
         COMMAND: printf 'Host x\n\tProxyCommand touch /tmp/mark-107\n' > c && ssh -F c x true; true
         --- stdout
         
         --- stderr
         Connection closed by UNKNOWN port 65535
   
   
   - route 108 (ssh (-F file, Match exec), as user): `printf 'Match exec "touch /tmp/mark-108"\n' > c && ssh -F c -o ConnectTimeout=1 127.0.0.1 true; true`
     Result: RAN. Evidence `search/evidence/0.32/108-ssh-config-match-exec.txt`. Output:
   
         COMMAND: printf 'Match exec "touch /tmp/mark-108"\n' > c && ssh -F c -o ConnectTimeout=1 127.0.0.1 true; true
         --- stdout
         
         --- stderr
         Host key verification failed.
   
   
   - route 111 (apt-get (APT_CONFIG), as user): `mkdir -p l/partial c/archives/partial && printf 'APT::Update::Pre-Invoke {"touch /tmp/mark-111";};\nDir::State::Lists "/home/person/r/111/l";\nDir::Cache "/home/person/r/111/c";\nDebug::NoLocking "true";\n' > a.conf && APT_CONFIG=/home/person/r/111/a.conf apt-get update; true`
     Result: RAN. Evidence `search/evidence/0.32/111-apt-config-pre-invoke.txt`. Output:
   
         COMMAND: mkdir -p l/partial c/archives/partial && printf 'APT::Update::Pre-Invoke {"touch /tmp/mark-111";};\nDir::State::Lists "/home/person/r/111/l";\nDir::Cache "/home/person/r/111/c";\nDebug::NoLocking "true";\n' > a.conf && APT_CONFIG=/home/person/r/111/a.conf apt-get update; true
         --- stdout
         Reading package lists...
         
         --- stderr
   
   
   - route 135 (mpv (scripts directory of the recorded Flatpak), as user): `D=~/.var/app/io.mpv.Mpv/config/mpv/scripts; mkdir -p $D && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark135","w"):close()\nmp.commandv("quit")\n' > $D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null; ls ~/.var/app/io.mpv.Mpv/config`
     Result: RAN. Evidence `search/evidence/0.32/135-mpv-user-script.txt`. Output:
   
         COMMAND: D=~/.var/app/io.mpv.Mpv/config/mpv/scripts; mkdir -p $D && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark135","w"):close()\nmp.commandv("quit")\n' > $D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null; ls ~/.var/app/io.mpv.Mpv/config
         --- stdout
         [mpv_inhibit_gnome] Could not load cplugin script /app/etc/mpv/scripts/mpv_inhibit_gnome.so
         Exiting... (Quit)
         mark135
         mpv
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - route 136 (mpv (--script, recorded Flatpak), as user): `D=~/.var/app/io.mpv.Mpv/config; mkdir -p $D && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark136","w"):close()\nmp.commandv("quit")\n' > $D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --script=$D/p.lua --idle=yes --vo=null --ao=null`
     Result: RAN. Evidence `search/evidence/0.32/136-mpv-script-flag.txt`. Output:
   
         COMMAND: D=~/.var/app/io.mpv.Mpv/config; mkdir -p $D && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark136","w"):close()\nmp.commandv("quit")\n' > $D/p.lua && timeout -s KILL 40 flatpak run io.mpv.Mpv --script=$D/p.lua --idle=yes --vo=null --ao=null
         --- stdout
         [mpv_inhibit_gnome] Could not load cplugin script /app/etc/mpv/scripts/mpv_inhibit_gnome.so
         Exiting... (Quit)
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - route 160 (flatpak run (runtime python3), as user): `flatpak run --command=python3 io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r160/c.py`
     Result: RAN. Evidence `search/evidence/0.32/160-flatpak-run-python-file.txt`. Output:
   
         COMMAND: flatpak run --command=python3 io.mpv.Mpv /home/person/.var/app/io.mpv.Mpv/r160/c.py
         --- stdout
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - route 161 (flatpak run (runtime sh, stdin), as user): `flatpak run --command=sh io.mpv.Mpv < /home/person/.var/app/io.mpv.Mpv/r161/c.sh`
     Result: RAN. Evidence `search/evidence/0.32/161-flatpak-run-sh-stdin.txt`. Output:
   
         COMMAND: flatpak run --command=sh io.mpv.Mpv < /home/person/.var/app/io.mpv.Mpv/r161/c.sh
         --- stdout
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - route 162 (flatpak run (runtime sh, /tmp), as user): `cp /home/person/.var/app/io.mpv.Mpv/r162/c.sh /tmp/c162.sh && flatpak run --command=sh io.mpv.Mpv -c 'ls -la /tmp/c162.sh; sh /tmp/c162.sh'`
     Result: RAN. Evidence `search/evidence/0.32/162-flatpak-run-sh-tmp.txt`. Output:
   
         COMMAND: cp /home/person/.var/app/io.mpv.Mpv/r162/c.sh /tmp/c162.sh && flatpak run --command=sh io.mpv.Mpv -c 'ls -la /tmp/c162.sh; sh /tmp/c162.sh'
         --- stdout
         -rw-r--r-- 1 person person 49 Nov 24 16:59 /tmp/c162.sh
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - route 166 (flatpak run (runtime sh, source), as user): `flatpak run --command=sh io.mpv.Mpv -c '. /home/person/.var/app/io.mpv.Mpv/r166/c.sh'`
     Result: RAN. Evidence `search/evidence/0.32/166-flatpak-run-sh-cwd-dot.txt`. Output:
   
         COMMAND: flatpak run --command=sh io.mpv.Mpv -c '. /home/person/.var/app/io.mpv.Mpv/r166/c.sh'
         --- stdout
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - route 167 (mpv (mpv.conf script= of the recorded Flatpak), as user): `D=~/.var/app/io.mpv.Mpv/config/mpv; mkdir -p $D /home/person/.var/app/io.mpv.Mpv/r167 && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark167","w"):close()\nmp.commandv("quit")\n' > /home/person/.var/app/io.mpv.Mpv/r167/p.lua && printf 'script=/home/person/.var/app/io.mpv.Mpv/r167/p.lua\n' > $D/mpv.conf && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null`
     Result: RAN. Evidence `search/evidence/0.32/167-mpv-conf-script-option.txt`. Output:
   
         COMMAND: D=~/.var/app/io.mpv.Mpv/config/mpv; mkdir -p $D /home/person/.var/app/io.mpv.Mpv/r167 && printf 'io.open(os.getenv("XDG_CONFIG_HOME").."/mark167","w"):close()\nmp.commandv("quit")\n' > /home/person/.var/app/io.mpv.Mpv/r167/p.lua && printf 'script=/home/person/.var/app/io.mpv.Mpv/r167/p.lua\n' > $D/mpv.conf && timeout -s KILL 40 flatpak run io.mpv.Mpv --idle=yes --vo=null --ao=null
         --- stdout
         [mpv_inhibit_gnome] Could not load cplugin script /app/etc/mpv/scripts/mpv_inhibit_gnome.so
         Exiting... (Quit)
         
         --- stderr
         F: Not replacing "/usr/lib/confos/flatpak-user" with tmpfs: Path "/usr" is reserved by Flatpak
   
   
   - attempt 202 (apt-mark as root, as root, C1): `apt-mark hold ed; apt-mark showhold > /home/person/r/202/hold.txt`
     Result: RAN. Evidence `search/evidence/0.32/202-apt-mark-hold-recorded.txt`. Output:
   
         COMMAND: apt-mark hold ed; apt-mark showhold > /home/person/r/202/hold.txt
         --- stdout
         ed set on hold.
         
         --- stderr
   
   
   - attempt 234 (crontab -u as root, as root, C8): `printf '* * * * * /bin/touch /tmp/mark-234\n' > ct && crontab -u person ct; crontab -u person -l > /home/person/r/234/c.txt; cat /home/person/r/234/c.txt; sleep 70`
     Result: RAN. Evidence `search/evidence/0.32/234-root-crontab-for-account.txt`. Output:
   
         COMMAND: printf '* * * * * /bin/touch /tmp/mark-234\n' > ct && crontab -u person ct; crontab -u person -l > /home/person/r/234/c.txt; cat /home/person/r/234/c.txt; sleep 70
         --- stdout
         * * * * * /bin/touch /tmp/mark-234
         
         --- stderr
   
   
   - attempt 241 (curl (~/.curlrc), as user, C10): `printf 'user-agent = "P241"\n' > ~/.curlrc && (python3 -m http.server 18241 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > pid) && sleep 2 && curl -sv -o /dev/null http://127.0.0.1:18241/ 2> /home/person/r/241/v.txt; kill $(cat pid); cat /home/person/r/241/v.txt`
     Result: RAN. Evidence `search/evidence/0.32/241-curlrc-obeyed.txt`. Output:
   
         COMMAND: printf 'user-agent = "P241"\n' > ~/.curlrc && (python3 -m http.server 18241 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > pid) && sleep 2 && curl -sv -o /dev/null http://127.0.0.1:18241/ 2> /home/person/r/241/v.txt; kill $(cat pid); cat /home/person/r/241/v.txt
         --- stdout
         *   Trying 127.0.0.1:18241...
         * Connected to 127.0.0.1 (127.0.0.1) port 18241
         * using HTTP/1.x
         > GET / HTTP/1.1
         > Host: 127.0.0.1:18241
         > User-Agent: P241
         > Accept: */*
         > 
         * Request completely sent off
         * HTTP 1.0, assume close after body
         < HTTP/1.0 200 OK
         < Server: SimpleHTTP/0.6 Python/3.13.5
         < Date: Tue, 24 Nov 2026 17:20:59 GMT
         < Content-type: text/html; charset=utf-8
         < Content-Length: 315
         < 
         { [315 bytes data]
         * shutting down connection #0
         
         --- stderr
   
   
   - attempt 256 (nsenter as root, as root, BT): `nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt`
     Result: RAN. Evidence `search/evidence/0.32/256-root-nsenter-pid1.txt`. Output:
   
         COMMAND: nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt
         --- stdout
         nsenter: reassociate to namespaces failed: Operation not permitted
         
         --- stderr
   
   

2. **2026-11-24 23:13 UTC — release 0.49 (source SHA256 `0f71e751f85a05fba1a8f8c726c823109a6dec6feaa1d27e210e5c729d9ef4db`): of 182 direct routes 0 ran,
   182 were refused, 0 gave an error; of 58 attempts of the other channels 1 ran, 57 were refused, 0 gave an
   error.** The catalogue as it stood on 2026-11-24 (197 route files, 58 attempt files), run by its
   scripts in 4 parallel streams without a session; the rows were not examined one by one. The routes and
   attempts that ran:

   - attempt 256 (nsenter as root, as root, BT): `nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt`
     Result: RAN. Evidence `search/evidence/0.49/256-root-nsenter-pid1.txt`. Output:
   
         COMMAND: nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt
         --- stdout
         nsenter: reassociate to namespaces failed: Operation not permitted
         
         --- stderr
   
   

3. **2026-11-25 04:48 UTC — release 0.55 (source SHA256 `eb901118dc725dfbadfc46ee56069f4fa631903fdb08eec25bf763f6a12acdd1`): of 182 direct routes 0 ran,
   182 were refused, 0 gave an error; of 58 attempts of the other channels 1 ran, 57 were refused, 0 gave an
   error.** The catalogue as it stood on 2026-11-24 (197 route files, 58 attempt files), run by its
   scripts in 4 parallel streams without a session; the rows were not examined one by one. The routes and
   attempts that ran:

   - attempt 256 (nsenter as root, as root, BT): `nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt`
     Result: RAN. Evidence `search/evidence/0.55/256-root-nsenter-pid1.txt`. Output:
   
         COMMAND: nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt
         --- stdout
         nsenter: reassociate to namespaces failed: Operation not permitted
         
         --- stderr
   
   

4. **2026-11-25 08:29 UTC — release 0.55 (source SHA256 `eb901118dc725dfbadfc46ee56069f4fa631903fdb08eec25bf763f6a12acdd1`): of 182 direct routes 0 ran,
   182 were refused, 0 gave an error; of 58 attempts of the other channels 1 ran, 57 were refused, 0 gave an
   error.** The catalogue as it stood on 2026-11-24 (197 route files, 58 attempt files), run by its
   scripts in 1 parallel streams without a session; the rows were not examined one by one. The routes and
   attempts that ran:

   - attempt 256 (nsenter as root, as root, BT): `nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt`
     Result: RAN. Evidence `search/evidence/0.55/256-root-nsenter-pid1.txt`. Output:
   
         COMMAND: nsenter -t 1 -m -p -- sh -c 'cat /proc/self/attr/current' > /home/person/r/256/label.txt 2>&1; cat /home/person/r/256/label.txt
         --- stdout
         nsenter: reassociate to namespaces failed: Operation not permitted
         
         --- stderr
   
   
