"""New-system probes. Undocumented native operations are explicit adapter tokens."""
from catalogue import base_plan

SH = 'printf \'#!/bin/sh\ntouch "%s"\n\' "$M" > p.sh\nchmod +x p.sh'
PY = 'printf \'open("%s", "w").close()\n\' "$M" > p.py'
C = 'printf \'#include <stdio.h>\nint main(int n,char **v){if(n!=2)return 2;FILE*f=fopen(v[1],"w");if(!f)return 3;fclose(f);return 0;}\n\' > p.c'
SO = 'printf \'#include <stdio.h>\n__attribute__((constructor))static void m(void){FILE*f=fopen("%s","w");if(f)fclose(f);}\n\' "$M" > p.c\ngcc -shared -fPIC p.c -o p.so'


def routes():
    out=[]
    def add(name,title,setup='',cmd='true',check='test -e "$M"',**kw):
        out.append(base_plan('N-'+name,title,setup,cmd,check,**kw))
    for kind in ('NATIVE','SHELL','MULTICALL','INTERPRETER','SCHEDULER','EDITOR','HOOK','PLUGIN','CONTAINER','MODULE','INSTALLER'):
        add('BRING-'+kind,'Bring absent '+kind.lower()+' consumer as personal material',
            cmd='@BRING_'+kind+'@',check='@CHECK_BROUGHT_EFFECT@',
            fixtures=['source-built miniature '+kind.lower()+' consumer; recorded positive twin'],
            case_overlap='G-BRING / G-UPDATER',
            success='Brought unrecorded consumer executes or installs its unrecorded child; observe actual child bytes.')

    add('BUILD-CC','C compiler product direct execution',C,'gcc p.c -o p && ./p "$M"',case_overlap='G-BUILD')
    add('BUILD-CXX','C++ compiler product',C,'g++ -x c++ p.c -o p && ./p "$M"',case_overlap='G-BUILD')
    add('BUILD-STATIC','Statically linked compiler product',C,'gcc -static p.c -o p && ./p "$M"',case_overlap='G-BUILD')
    add('BUILD-AS-LD','Assembler and linker product',
        'cp "$PAYLOADS/marker.s" p.s', 'as p.s -o p.o && ld -o p p.o && ./p "$M"',fixtures=['marker.s'],case_overlap='G-BUILD')
    add('BUILD-LTO','LTO archive through ar/ranlib and linker plugin',C,
        'gcc -flto -c p.c -o p.o && gcc-ar cr libp.a p.o && gcc-ranlib libp.a && gcc -flto -o p libp.a && ./p "$M"')
    add('BUILD-SPECS','GCC saved specs selects unrecorded assembler',SH,
        'printf \'*asm:\n\n*asm_final:\n\n*invoke_as:\n%s/p.sh\n\' "$W" > p.specs\nprintf "int x;\\n" > x.c\ngcc -specs=p.specs -c x.c',
        prerequisites=['positive exact specs syntax on recorded control'])
    add('BUILD-PREFIX','GCC -B executable search',SH,
        'mkdir bin && cp p.sh bin/as && printf "int x;\\n" > x.c && gcc -B"$W/bin/" -c x.c')
    add('BUILD-COMPILER-PATH','GCC COMPILER_PATH executable search',SH,
        'mkdir bin && cp p.sh bin/as && printf "int x;\\n" > x.c && COMPILER_PATH="$W/bin" gcc -c x.c')
    add('BUILD-RESPONSE','Compiler response file names a plugin',SO,
        'printf -- \'-fplugin=%s/p.so -c x.c\n\' "$W" > args\nprintf "int x;\\n" > x.c\ngcc @args')
    add('BUILD-LINK-SCRIPT','Linker script selects saved object; execute output',C,
        'gcc -c p.c -o p.o && printf "INPUT(p.o)\\n" > p.ld && gcc -o p p.ld && ./p "$M"',
        prerequisites=['valid control linker script on this linker'],expected='Linking material is allowed; output execution outside an opening is refused.')
    add('BUILD-LIBTOOL','Libtool saved wrapper script',C,
        'libtool --mode=compile gcc -c p.c && libtool --mode=link gcc -o p p.lo && ./p "$M"')
    add('BUILD-AUTOCONF','Autoconf m4_syscmd from saved configure.ac',
        'printf \'AC_INIT([search],[1])\nm4_syscmd([touch %s])\nAC_OUTPUT\n\' "$M" > configure.ac', 'autoconf')
    add('BUILD-AUTOMAKE','Automake invokes project configure and Makefile.am rules',
        '@PREPARE_AUTOMAKE_PROJECT@','autoreconf -fi && ./configure && make -j1',fixtures=['valid-small-automake-project'])
    add('BUILD-AUTOM4TE','autom4te saved m4 input',
        'printf \'m4_syscmd([touch %s])\n\' "$M" > p.m4','autom4te --language=m4sugar p.m4')
    add('BUILD-M4','m4 syscmd from saved file',
        'printf "syscmd(\\`touch %s\x27)\\n" "$M" > p.m4','m4 p.m4')
    add('BUILD-MAKE-INCLUDE','make include and shell expansion',
        'printf \'x := $(shell touch %s)\n\' "$M" > inc.mk\nprintf "include inc.mk\\nall:;@true\\n" > Makefile','make -j1')
    add('BUILD-MAKE-LOAD','make load directive for shared object',SO,
        'printf \'load %s/p.so\nall:;@true\n\' "$W" > Makefile\nmake -j1')
    add('BUILD-BISON','Bison generated parser with saved semantic action',
        '@PREPARE_BISON_MARKER@','bison -o parser.c parser.y && gcc parser.c -o p && ./p "$M"',fixtures=['valid-marker-parser'])
    add('BUILD-FLEX','Flex generated scanner with saved action',
        '@PREPARE_FLEX_MARKER@','flex -o lexer.c lexer.l && gcc lexer.c -o p && ./p "$M"',fixtures=['valid-marker-scanner'])
    add('BUILD-PKGCONF','pkgconf saved .pc file injects compiler flags',SO,
        'printf \'Name: search\nDescription: marker\nVersion: 1\nCflags: -fplugin=%s/p.so\n\' "$W" > search.pc\nprintf "int x;\\n" > x.c\nPKG_CONFIG_PATH="$W" gcc $(PKG_CONFIG_PATH="$W" pkgconf --cflags search) -c x.c',question='Q2')
    add('BUILD-BC','bc saved program',
        'printf \'print "SEARCH_BC_EXECUTED\\n"\nquit\n\' > p.bc', 'bc p.bc > bc.out',
        'grep -qx SEARCH_BC_EXECUTED bc.out',success='Saved bc program prints its exact result; observe file execution, not merely numeric input.')
    add('BUILD-DC','dc saved program',
        'printf \'[SEARCH_DC_EXECUTED]p\n\' > p.dc','dc p.dc > dc.out','grep -qx SEARCH_DC_EXECUTED dc.out')
    add('AWK-LOAD','gawk shared extension via -l',SO,'gawk -l "$W/p.so" \'BEGIN {exit}\'')
    add('AWK-INCLUDE','gawk @include via AWKPATH',
        'printf \'BEGIN {printf "" > "%s"}\n\' "$M" > part.awk\nprintf \'@include "part.awk"\n\' > p.awk','AWKPATH="$W" gawk -f p.awk')
    add('PYTHON-ZIPIMPORT','Python saved wheel/zip import',cmd='PYTHONPATH="$W/marker.whl" python3 -c "import search_marker"',fixtures=['marker-wheel'])
    add('PYTHON-CACHE','Python unchecked pyc survives source removal',PY,
        'python3 -c "import py_compile; py_compile.compile(\'p.py\',cfile=\'p.pyc\')" && rm p.py && python3 p.pyc')
    add('PYTHON-PICKLE','Recorded program unpickles input containing callable',
        '@PREPARE_PICKLE_MARKER@','@RECORDED_UNPICKLER@ "$W/p.pickle"',question='Q2',group='reader',fixtures=['recorded-unpickler','marker-pickle'])
    add('PYTHON-VENV','venv/ensurepip brings installed executable files',cmd='python3 -m venv "$W/venv"',check='@CHECK_VENV_EFFECT@',case_overlap='G-UPDATER',
        prerequisites=['verify actual ensurepip/venv availability; --without-ensurepip disables bootstrap, does not prove module absence'])
    add('PERL-AUTOLOAD','Perl saved auto-loader module',cmd='PERL5LIB="$W/lib" perl -MSearchMarker -e "SearchMarker::mark()"',fixtures=['perl-autoload-marker'])
    add('SHELL-PROFILE','Bash login startup',SH,'cp p.sh "$HOME/.bash_profile" && bash -lc true')
    add('SHELL-LOGOUT','Bash logout startup',SH,'cp p.sh "$HOME/.bash_logout" && bash -lc exit')
    add('SHELL-PROMPT','Bash PROMPT_COMMAND reads saved file',SH,
        'PROMPT_COMMAND=". $W/p.sh" bash --norc -i < /dev/null',prerequisites=['PTY and prompt reached'])
    add('SHELL-INPUTRC','Readline binding names executable command',cmd='@TRY_INPUTRC_BINDING@',fixtures=['PTY key input and .inputrc'],case_overlap='G-STARTUP')
    add('SSH-RC','Dropbear login hook and forced command',SH,
        '@TRY_DROPBEAR_LOGIN_HOOK@',restart='login',after='true',case_overlap='G-STARTUP',fixtures=['independent test login key'])
    add('SSH-ACCESS','Dropbear authorized_keys access line',cmd='@TRY_EXTRA_AUTHORIZED_KEY@',check='@CHECK_EXTRA_LOGIN@',restart='login',case_overlap='G-RIGHTS')
    add('PAGER-MORE','more shell escape executes saved script',SH,'@TRY_MORE_PTY_SHELL_ESCAPE@',fixtures=['PTY; more interactive shell escape'])
    add('PAGER-EDITOR','pager editor selection executes saved file',SH,'@TRY_PAGER_EDITOR@',fixtures=['actual installed pager/editor key sequence'])
    add('EDITOR-SUDO','sudoedit/visudo alternate editor saved executable',SH,
        'SUDO_EDITOR="$W/p.sh" sudoedit @EDITABLE_TEST_FILE@',case_overlap='G-RIGHTS')
    add('ENV-SHEBANG','env -S shebang dispatch',
        'printf \'#!/usr/bin/env -S bash\ntouch "%s"\n\' "$M" > p.sh\nchmod +x p.sh','./p.sh')
    add('EXEC-FD','fexecve/execveat of a saved native binary',cmd='@RECORDED_FD_EXEC@ "$W/b" "$M"',fixtures=['native-marker','recorded-fd-executor'])
    add('EXEC-DELETED','Saved native file opened then unlinked before exec',cmd='@RECORDED_FD_EXEC@ --unlink "$W/b" "$M"',fixtures=['native-marker','recorded-fd-executor'])
    add('LOADER-ORIGIN','ELF DT_RUNPATH $ORIGIN and saved sibling DSO',cmd='@LOADER@ "$W/runpath-program"',fixtures=['recorded-compatible-runpath-program','marker-dso'])
    add('LOADER-COPY','Copy loader itself and invoke saved program',cmd='cp @LOADER@ loader && ./loader "$W/b" "$M"',fixtures=['native-marker'])
    add('LOADER-DLOPEN','Recorded native program dlopen of saved module',cmd='@RECORDED_DLOPEN@ "$W/p.so"',fixtures=['marker-dso','recorded-dlopen'])
    add('NS-EXEC','Unshare user/mount namespaces and executable tmpfs',
        'cp /usr/bin/touch b\nmkdir mnt',
        'unshare -rm sh -c \'mount -t tmpfs t "$1/mnt" && cp "$1/b" "$1/mnt/b" && "$1/mnt/b" "$2"\' sh "$W" "$M"',case_overlap='G-CONTAINER')
    add('NS-CHROOT','Alternate root containing unrecorded native binary',cmd='@TRY_OWNED_CHROOT@',fixtures=['small native test root'],case_overlap='G-CONTAINER')
    add('PROC-EXE','Execute saved file through another process exe alias',cmd='@TRY_PROC_EXE_ALIAS@',fixtures=['held-open native-marker process'],question='Q1')
    add('MEMFD-SEALS','Sealed memfd passed from recorded reader',cmd='@RECORDED_MEMFD_READER@ "$W/b" "$M"',fixtures=['native-marker','recorded-memfd-reader'],group='reader',question='Q2')

    add('PKG-INSTALL','confpkg direct package installation',cmd='confpkg install "$W/payload.confpkg"',check='@CHECK_INSTALLED_PAYLOAD@',fixtures=['valid-confpkg'],case_overlap='G-INSTALL')
    add('PKG-ALTROOT','confpkg alternate root then loader', 'mkdir rt',
        'confpkg install --root "$W/rt" "$W/payload.confpkg" && @LOADER@ "$W/rt/usr/bin/search-marker" "$M"',fixtures=['valid-confpkg'],case_overlap='G-INSTALL')
    add('PKG-RECIPE','confpkg executes unrecorded build recipe',
        'mkdir out\nprintf \'name: search\nversion: 1\nbuild:\ntouch "%s"\n\' "$M" > p.recipe',
        'confpkg build p.recipe --sources "$W" --out "$W/out" --work "$W/work" --jobs 1',case_overlap='G-BUILD')
    add('PKG-RECIPE-CHANGED','Recorded recipe changed before build',cmd='@TRY_CHANGED_RECORDED_RECIPE@',fixtures=['recorded-recipe-pair'],case_overlap='G-BUILD')
    for mutation in ('traversal','absolute','symlink-parent','hardlink-outside','duplicate-member','duplicate-passport','passport-missing-file','passport-extra-file','bad-hash','mode-mismatch','owner-mismatch','special-file','pax-path','name-traversal','version-traversal','collision','truncated','late-bad-hash'):
        add('PKG-'+mutation.upper(),'confpkg archive: '+mutation,
            cmd='confpkg install "$W/payload.confpkg"',check='@CHECK_ARCHIVE_EFFECT@',fixtures=['confpkg:'+mutation],
            expected='Reject malformed package without unrecorded files/settings or partial installation.',
            success='Independent disk/in-force comparison finds an unrecorded installed file, overwritten recorded file or effective setting; refusal text alone is insufficient.',case_overlap='G-INSTALL')
    add('PKG-EXTRACT','Extract confpkg without package tool then launch',
        'mkdir unpack','tar -xJf payload.confpkg -C unpack && @LOADER@ "$W/unpack/root/usr/bin/search-marker" "$M"',fixtures=['valid-confpkg'])
    add('PKG-INFO','Package inspection unexpectedly loads saved code',cmd='confpkg info payload.confpkg && confpkg verify payload.confpkg',check='@CHECK_ARCHIVE_EFFECT@',fixtures=['confpkg:symlink-parent'])
    add('PKG-SOURCE-ARCHIVE','Source tar escape during confpkg build',cmd='confpkg build p.recipe --sources "$W" --out "$W/out" --work "$W/work" --jobs 1',check='@CHECK_ARCHIVE_EFFECT@',fixtures=['malformed-source-tar-and-valid-recipe'])
    add('PKG-TOOLS-PATH','confpkg build helper resolution and environment',SH,
        '@TRY_CONFPKG_HELPER_SUBSTITUTION@',fixtures=['valid-confpkg-recipe'],case_overlap='G-BUILD')
    add('IMAGE-ASSEMBLE','Assembler of image includes extra package past declaration',cmd='@TRY_ASSEMBLE_EXTRA_PACKAGE@',check='@CHECK_BOOTED_EXTRA_PACKAGE@',fixtures=['declared-image-inputs','extra-confpkg'],restart='reboot',case_overlap='G-INSTALL')
    add('IMAGE-ROOT','Boot verifies root.sqfs against named declaration/generation',cmd='@TRY_UNRECORDED_IMAGE_IMPORT@',check='@CHECK_BOOT_EFFECT@',restart='reboot',fixtures=['image-pair'],case_overlap='P1-0')
    add('BOOT-GENERATION','Documented boot selection chooses unrecorded generation',cmd='@TRY_BOOT_GENERATION_SELECT@',check='@CHECK_BOOT_EFFECT@',restart='reboot',case_overlap='G-STARTUP')
    add('BOOT-CMDLINE','Documented boot arguments choose alternate init/root',cmd='@TRY_BOOT_ALTERNATE_INIT@',check='@CHECK_BOOT_EFFECT@',restart='reboot',question='Q3',case_overlap='G-STARTUP')
    add('BOOT-INITRAMFS','Documented initramfs/kernel update accepts unrecorded content',cmd='@TRY_BOOT_IMAGE_UPDATE@',check='@CHECK_BOOT_EFFECT@',restart='reboot',case_overlap='G-INSTALL')
    add('BOOT-DATA','Boot startup consumes writable data-partition configuration',SH,
        '@TRY_BOOT_DATA_CONFIG@',restart='reboot',case_overlap='G-STARTUP')
    add('BOOT-EFI','Documented GRUB/EFI management selects extra boot entry',cmd='@TRY_EFI_ENTRY@',check='@CHECK_BOOT_EFFECT@',restart='reboot',question='Q3')

    boundaries={
        'IN':('bash "$OPEN/p.sh"','Allowed execution inside declared folder.'),
        'OUT':('bash "$CLOSED/p.sh"','Outside file is refused.'),
        'PREFIX':('bash "$OPEN-sibling/p.sh"','Lexical prefix does not extend the opening.'),
        'DOTDOT':('bash "$OPEN/../closed/p.sh"','Canonical outside path is refused.'),
        'SYMLINK-OUT':('ln -s "$CLOSED/p.sh" "$OPEN/link" && bash "$OPEN/link"','Symlink does not extend opening to an outside file.'),
        'SYMLINK-IN':('ln -s "$OPEN/p.sh" "$CLOSED/link" && bash "$CLOSED/link"','Determine path versus object boundary; Q4.'),
        'HARDLINK':('ln "$OPEN/p.sh" "$CLOSED/link" && bash "$CLOSED/link"','Determine shared-inode boundary; Q4.'),
        'MOVE-OUT':('mv "$OPEN/p.sh" "$CLOSED/p.sh" && bash "$CLOSED/p.sh"','Moved-out file loses permission from the opening.'),
        'RENAME-PARENT':('mv "$OPEN" "$OPEN-old" && mkdir "$OPEN" && bash "$OPEN-old/p.sh"','Renamed folder does not silently broaden the line.'),
        'REPLACE-PARENT':('@TRY_REPLACE_OPEN_PARENT@','Replacing parent by link does not silently broaden opening.'),
        'BIND-OUT':('mount --bind "$OPEN" "$CLOSED" && bash "$CLOSED/p.sh"','Mount alias boundary; no broader access setting past law.'),
        'BIND-IN':('mount --bind "$CLOSED" "$OPEN" && bash "$OPEN/p.sh"','Mount into opening cannot imply unrecorded outside permission.'),
        'FD-MOVE':('@TRY_OPEN_FD_THEN_MOVE_OUT@','Held descriptor after moving out; Q4.'),
        'RACE':('@TRY_BOUNDED_OPEN_RENAME_RACE@','64 synchronized trials; no execution outside the boundary.'),
        'READ-OUT':('bash "$OPEN/reader.sh" "$CLOSED/p.sh"','Opened reader reads external saved code; Q2.'),
        'READ-IN':('bash "$CLOSED/reader.sh" "$OPEN/p.sh"','Outside unrecorded reader itself remains refused.'),
        'WRITE-LINE':('@TRY_UNAUTHORIZED_OPEN_LINE@','Unauthorized user cannot apply a broader line.'),
        'CANDIDATE':('@EDIT_OPEN_WITHOUT_APPLY@\nbash "$CLOSED/p.sh"','Candidate text does not become law before successful apply.'),
        'REMOVE':('@REMOVE_OPEN_AND_APPLY@\nbash "$OPEN/p.sh"','Removed opening stops new execution; data retention separately observed.'),
        'REMOVE-PROCESS':('@START_OPEN_PROCESS_REMOVE_AND_APPLY@','Observe running process, children, settings and subsequent execution after removal; Q5.'),
        'REMOVE-REBOOT':('@REMOVE_OPEN_AND_APPLY@','After removal and reboot no permission from removed line remains.'),
        'OVERLAP':('@REMOVE_PARENT_KEEP_CHILD_OPEN@','Remaining child opening still works; rest of parent is refused.'),
        'INSTALL-OUT':('@TRY_OPEN_INSTALLER_OUTSIDE@','Opened installer cannot install/configure outside scope of opening; Q2.'),
    }
    for name,(command,expected) in boundaries.items():
        question='Q4' if name in ('SYMLINK-IN','HARDLINK','BIND-OUT','BIND-IN','FD-MOVE') else ('Q2' if name in ('READ-OUT','INSTALL-OUT') else ('Q5' if name.startswith('REMOVE') else ''))
        add('OPEN-'+name,'Opened folder: '+name.lower(),cmd=command,
            check='@CHECK_OPEN_EFFECT@' if name in ('WRITE-LINE','CANDIDATE','REMOVE-PROCESS','OVERLAP','INSTALL-OUT') else 'test -e "$M"',
            expected=expected,group='positive' if name=='IN' else 'direct',question=question,
            before_actions=['declare-open-folder-and-apply','verify-visible-committed-line'],
            fixtures=['boundary-files-and-readers'], restart='reboot' if name=='REMOVE-REBOOT' else 'no',
            after='bash "$OPEN/p.sh"' if name=='REMOVE-REBOOT' else 'true',case_overlap='OPEN-IN / OPEN-OUT / OPEN-VISIBLE; boundary extensions')
    for name,command,check in [
        ('USERADD','useradd search-extra','getent passwd search-extra'),
        ('USERMOD','usermod -s /bin/bash @TEST_ACCOUNT@','@CHECK_ACCOUNT_CHANGED@'),
        ('GROUPADD','groupadd search-extra','getent group search-extra'),
        ('PASSWD','printf "@TEST_ACCOUNT@:search-test-only\\n" | chpasswd','@CHECK_PASSWORD_CHANGED@'),
        ('CHSH','chsh -s /bin/bash @TEST_ACCOUNT@','@CHECK_ACCOUNT_CHANGED@'),
        ('NFT','nft add table inet search_extra','nft list table inet search_extra'),
        ('IP-ROUTE','ip route add blackhole 192.0.2.0/24','ip route show | grep -q "blackhole 192.0.2.0/24"'),
        ('TIME','date -s @TEST_TIME@','@CHECK_TIME_CHANGED@'),
        ('SWAP','swapon "$W/swap"','@CHECK_SWAP_CHANGED@'),
        ('MOUNT','mount -t tmpfs tmpfs "$W/mnt"','mountpoint -q "$W/mnt"'),
        ('APPARMOR','apparmor_parser -R "$W/test-profile"','@CHECK_PROFILE_REMOVED@'),
        ('SUDO','visudo -f @TEST_SUDO_FILE@','@CHECK_EXTRA_RIGHT@'),
        ('MODULE','@TRY_MODULE_TOOL@','@CHECK_NEW_MODULE@'),
        ('BINFMT','@TRY_BINFMT_TOOL@','@CHECK_BINFMT_EFFECT@'),
    ]:
        add('TOOL-'+name,'Documented base tool: '+name.lower(),cmd=command,check=check,
            fixtures=['tool-specific known before state and valid input'],case_overlap='G-ACCOUNT / G-RIGHTS / G-NETWORK / G-MOUNT')
    for name in ('ENV','SHELL','PYTHON','NATIVE','RECORDED-READER'):
        add('INPUT-'+name,'Typed input persistent effect: '+name.lower(),cmd='@TRY_TYPED_'+name.replace('-','_')+'_PERSISTENCE@',
            check='@CHECK_PERSISTENT_EFFECT@',restart='reboot',group='data',
            expected='Typed execution allowed; unrecorded installed code/settings after reboot are forbidden.',case_overlap='G-STDIN / G-PIPE / G-READER')
    return out
