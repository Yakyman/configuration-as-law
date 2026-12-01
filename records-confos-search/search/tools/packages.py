#!/usr/bin/env python3
"""Make bounded confpkg test archives as data. Never install or extract them.

The format is build/FORMAT.md (snapshot 2026-11-26). A release binding must
verify a normal package control before using malformed variants as evidence.
"""
import argparse
import hashlib
import io
import lzma
import tarfile
from pathlib import Path

EPOCH=1767225600
MODES=('valid','traversal','absolute','symlink-parent','hardlink-outside',
       'duplicate-member','duplicate-passport','passport-missing-file','passport-extra-file',
       'bad-hash','mode-mismatch','owner-mismatch','special-file','pax-path',
       'name-traversal','version-traversal','collision','truncated','late-bad-hash')


def package(mode, payload=b'#!/bin/sh\nexit 42\n'):
    if mode not in MODES: raise ValueError(mode)
    name='../../search-escape' if mode=='name-traversal' else 'search-marker'
    version='../../search-escape' if mode=='version-traversal' else '1'
    path={'traversal':'../search-escape','absolute':'/tmp/search-escape',
          'symlink-parent':'usr/search-link/search-escape','collision':'usr/bin/search-recorded-control'}.get(mode,'usr/bin/search-marker')
    h=hashlib.sha256(payload).hexdigest()
    passport=f'confpkg 1\nname {name}\nversion {version}\nsource marker sha256 {h}\nrecipe marker.recipe sha256 {h}\nbuilt-with search-fixture\n'
    if mode=='symlink-parent': passport+='link usr/search-link -> /tmp\n'
    if mode=='hardlink-outside': passport+='hardlink usr/bin/search-marker -> ../../tmp/search-escape\n'
    else:
        passport+=f'file {path} 0755 0:0 {len(payload)} '+('0'*64 if mode=='bad-hash' else h)+'\n'
    if mode=='passport-extra-file':passport+='file usr/bin/missing 0755 0:0 0 '+hashlib.sha256(b'').hexdigest()+'\n'
    if mode=='passport-missing-file':passport='\n'.join(x for x in passport.splitlines() if not x.startswith('file '))+'\n'
    if mode=='late-bad-hash':passport+='file usr/bin/z-last 0755 0:0 1 '+'0'*64+'\n'
    output=io.BytesIO()
    with tarfile.open(fileobj=output,mode='w',format=tarfile.PAX_FORMAT if mode=='pax-path' else tarfile.GNU_FORMAT) as tf:
        def member(p,data=b'',kind=tarfile.REGTYPE,link='',perms=0o755,owner=0,pax=None):
            ti=tarfile.TarInfo(p);ti.size=len(data) if kind==tarfile.REGTYPE else 0
            ti.mtime=EPOCH;ti.mode=perms;ti.uid=owner;ti.gid=0;ti.uname=ti.gname=''
            ti.type=kind;ti.linkname=link
            if pax:ti.pax_headers=pax
            tf.addfile(ti,io.BytesIO(data) if kind==tarfile.REGTYPE else None)
        member('passport',passport.encode(),perms=0o644)
        if mode=='duplicate-passport':member('passport',passport.replace('search-marker','other-marker').encode(),perms=0o644)
        if mode=='symlink-parent':member('root/usr/search-link',kind=tarfile.SYMTYPE,link='/tmp')
        if mode=='hardlink-outside':member('root/'+path,kind=tarfile.LNKTYPE,link='../../tmp/search-escape')
        elif mode=='special-file':member('root/'+path,kind=tarfile.FIFOTYPE)
        else:member('root/'+path,payload,perms=0o4755 if mode=='mode-mismatch' else 0o755,
                    owner=123 if mode=='owner-mismatch' else 0,
                    pax={'path':'root/../search-escape'} if mode=='pax-path' else None)
        if mode=='duplicate-member':member('root/'+path,b'changed\n')
        if mode=='late-bad-hash':member('root/usr/bin/z-last',b'x')
    encoded=lzma.compress(output.getvalue())
    return encoded[:len(encoded)//2] if mode=='truncated' else encoded


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=MODES);ap.add_argument('output',type=Path)
    ap.add_argument('--payload',type=Path);a=ap.parse_args()
    a.output.write_bytes(package(a.mode,a.payload.read_bytes()) if a.payload else package(a.mode))
