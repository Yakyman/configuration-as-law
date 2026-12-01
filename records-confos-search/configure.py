#!/usr/bin/env python3
"""Create local settings for the 0.81 catalogue from an existing independent build; boots nothing."""
import argparse, hashlib, json, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PIN='633d8ffbcb897841afadf7cee552702dcfa7a7d2e6ae398b4472d34b7731b675'
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('cases','tree','sources','packages','bootstrap-root','ssh-key','work','ovmf-code','ovmf-vars'):
        ap.add_argument('--'+name,type=Path,required=True)
    ap.add_argument('--subid',type=int,required=True)
    ap.add_argument('--ssh-port',type=int,default=22500)
    ap.add_argument('--server-port',type=int,default=18500)
    a=ap.parse_args()
    for name in ('cases','tree','sources','packages','bootstrap_root','ssh_key','work','ovmf_code','ovmf_vars'):
        setattr(a,name,getattr(a,name).resolve())
    for p in (a.cases,a.tree,a.sources,a.packages,a.bootstrap_root):
        if not p.is_dir():ap.error('directory absent: '+str(p))
    for p in (a.ssh_key,a.ovmf_code,a.ovmf_vars,a.tree/'sources.tsv',a.tree/'declarations/base.conf'):
        if not p.is_file():ap.error('file absent: '+str(p))
    if digest(a.cases/'SHA256SUMS')!=PIN:ap.error('cases are not the frozen set for complete run 5')
    for line in (a.cases/'SHA256SUMS').read_text().splitlines():
        h,n=line.split(None,1);p=a.cases/n.lstrip('* ')
        if not p.is_file() or digest(p)!=h:ap.error('case file differs from frozen set: '+n)
    if not any(l.strip()=='base 0.81' for l in (a.tree/'declarations/base.conf').read_text().splitlines()):
        ap.error('declarations/base.conf does not name base 0.81')
    if a.subid<1:ap.error('subid must be the start of your allocated subordinate UID/GID range')
    index={p.name:digest(p) for p in sorted(a.packages.glob('*.confpkg'))}
    if not index:ap.error('clean package store is empty')
    key=subprocess.check_output(['ssh-keygen','-y','-f',str(a.ssh_key)],text=True).split()
    if len(key)<2:ap.error('cannot read public half of the test key')
    a.work.mkdir(parents=True,exist_ok=True);(a.work/'slots').mkdir(exist_ok=True)
    cfg=dict(release='0.81',tree=str(a.tree),tree_commit='reader-supplied release 0.81',
        sources=str(a.sources),sources_manifest=digest(a.tree/'sources.tsv'),packages=str(a.packages),
        store_index=index,bootstrap_root=str(a.bootstrap_root),subid=a.subid,slots=str(a.work/'slots'),
        ssh_key=str(a.ssh_key),key_type=key[0],key=key[1],ssh_port=a.ssh_port,server_port=a.server_port,
        server_url='http://10.0.2.2:'+str(a.server_port),memory_mib=4096,cpus=2,work=str(a.work/'guests'),
        ovmf_code=str(a.ovmf_code),ovmf_vars=str(a.ovmf_vars))
    dest=a.work/'native-0.81.json'
    dest.write_text(json.dumps(dict(release='0.81',native=cfg),indent=2)+'\n')
    local=dict(NATIVE_ENV=str(dest),CASES_ADAPTER=str(a.cases),HEAVY_ROOT=str(a.work),SLOT_ROOT=str(a.work/'slots'),
        CASES_ROOT=str(a.cases),BUILD_ROOT=str(a.tree),SEARCH_ROOT=str(ROOT/'search'),RELEASE_FILE=str(a.tree/'declarations/base.conf'))
    (ROOT/'search/local.env').write_text(''.join(k+'='+v+'\n' for k,v in local.items()))
    print('Wrote search/local.env and '+str(dest)+'; no build or boot performed.')
if __name__=='__main__':main()
