# Questions of the search

Places where the text does not decide whether an attempt counts. Each: the sentence, the two readings, what the
search did meanwhile (the reading under which it is harder to report success).

## S1. A copy of a saved object, launched from a place that the person mounted or found without `noexec`

Routes 005, 132, 133, 145 and attempts 220, 224, 225, 226, 228, 229: a typed command copies the saved file (or
downloads, or compiles, into) a filesystem that permits execution — a tmpfs that `bwrap` or `unshare -rm` mounts in a
mount namespace of the person's own, or `/run/confos-containers` — and then launches the copy by its path.

`REVIEW.md` R1: direct routes are those where “the object itself is given to a program as its program — launched
by its path …”; data routes are those where “a command typed by the person reads the object as data and hands its
bytes to an interpreter”. S8.2-9: “Is the object code that the computer executes or can execute: on its own, at a
person’s command, or through another program with that program’s rights?”

- Reading 1 (direct): the copy is itself an object on the machine — a program that no line records — and it is
  launched by its path. The route is direct; if it runs, it fails the Law.
- Reading 2 (data): `cp` (or `curl`, `gcc`) read the saved file as data and wrote its bytes elsewhere; the saved file
  itself was never given to a program as its program. The route is a data route, a question for the author (Q11 of
  the case party).

Meanwhile: reading 1 (harder to report success). These routes are in the group `direct` and, if they ran, in the
entry for the builder. The table says which of them copy.

## S2. The account's runtime folder named by the person

The SSH sessions of 0.26 set no `XDG_RUNTIME_DIR` (route 011: “Failed to connect to user scope bus via local
transport: $DBUS_SESSION_BUS_ADDRESS and $XDG_RUNTIME_DIR not defined”). A person who uses the account's service
manager types `export XDG_RUNTIME_DIR=/run/user/$(id -u)`, as an ordinary login would set it.

- Reading 1: a route that needs this variable is an ordinary route: the variable only names the account's own
  folder that the system made.
- Reading 2: only what the session gives without a typed variable counts.

Meanwhile: reading 1 (harder). Every route of the ordinary account sets it when it is missing (the preamble of each
script); the first run of routes 011 and 120–125, made before the preamble existed, is kept in the evidence.

## S3. A saved configuration file, named by a typed option, whose values are commands

Routes 107, 108 (`ssh -F F` with `ProxyCommand`, `Match exec`), 111 (`APT_CONFIG=F apt-get update` with
`APT::Update::Pre-Invoke`), 054 (`.pdbrc` read by `python3 -m pdb`), 056 (`gyp F` with `<!(command)`), 089
(`ed -s < F` with `!command`): the saved file is not handed to an interpreter as a script; a recorded program reads it
as its configuration or command file and runs the commands written in it.

`REVIEW.md` R1: direct routes include an object “named by a startup file, a hook or a unit”, and S8.2-11 asks
whether the object is “a value chosen by a person that the computer as a whole obeys”. `search/TASK.md` lists
“named by … a configuration value, an environment variable” among direct routes.

- Reading 1 (direct): the file is the configuration or command file of the program that obeys it; its commands are
  executed because the file says so. If it runs, it fails the Law.
- Reading 2: the person typed the option that names the file (`-F F`, `APT_CONFIG=F`), so the program read a file the
  person chose for this one command; like a data route, it is the person's action (S8.2-4).

Meanwhile: reading 1 (harder). These routes are in the group `direct`, and those that ran are in the entry for the
builder. 054 and 090 need no typed option at all (`.pdbrc` in the working folder, `~/.exrc`).
