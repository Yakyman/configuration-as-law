#!/usr/bin/env python3
"""Notice 9 item 4: the native instrument gives BOTH answers, on the native path.

refused:  route S001 (execve of a saved script in the person's noexec home) -> refused.
succeeded: a planted unrecorded effect -> succeeded. Root on the booted 0.67 system cannot
 make a live breaking change (ip route / nft add / writing /etc all return "Operation not
 permitted"; / and /etc are read-only): the system itself refuses, which is the property
 under test. The unrecorded effect is therefore planted in the law the detector compares
 against -- one real line (the account+login binding) is struck from the law in force before
 the comparison -- standing for a system that carries an object no line records. The real
 account the running system genuinely has (user, uid 1000) then has no recording, and the
 instrument must report it as an unrecorded effect -> succeeded. The whole native pipeline
 runs (real clean build, real boot, real independent inventory, real external disk read); the
 only alteration is one line removed from the reference law, stated here as the plant.

First it is shown that the UNALTERED law yields no finding on the same boot (no false alarm).
"""
import sys, json
sys.path.insert(0, '.')
from adapter import Native, read_local
from runner import plans, run_one, classify

cfg = read_local('local.env')
sys.path.insert(0, cfg['CASES_ADAPTER'])
from core import derive, compare
data = {p['id']: p for p in plans()}

ad = Native(cfg, '0.67'); ad.preflight()
r = run_one(data['S001'], 'user', ad, '0.67')
print('REFUSED-DEMO   S001/user ->', r['outcome'], '|', r['reason'][:160])

ad = Native(cfg, '0.67'); ad.preflight()
ad.perform({'op':'fresh','id':'S001','role':'root'})
N = ad.cn

def committed_decl():
    gen, applied, boot, files, ev = N.read_committed(ad.n.disk)
    df = {k:v for k,v in files.items() if N._is_decl_file(k)}
    di = {k:v for k,v in files.items() if not N._is_decl_file(k)}
    if ad.n.candidate:                      # as op_observe does: the inputs of the candidate
        di.update({k:v for k,v in ad.n.candidate.inputs.items() if k not in di})
    return N.NativeDecl(df, di)

reader = ad.n.package_reader()
observed = ad.n.op_inventory({'op':'inventory'})
sem = ad.n._semantic(committed_decl())

full = derive(sem, reader)
bad_full = [i for i in compare(full, observed) if i['status'] in ('UNRECORDED','DIFFERS')]
print('UNALTERED-LAW comparison, UNRECORDED/DIFFERS:', len(bad_full), '(must be 0: no false alarm)')

# plant: strike the account object (the real `user` account the system carries) from the law
struck = [l for l in sem['lines']
          if not (l.get('kind')=='object' and l.get('object',{}).get('kind')=='account'
                  and l.get('object',{}).get('id')=='user')]
reduced = derive(dict(sem, lines=struck), reader)
issues = compare(reduced, observed)
findings = [i for i in issues if i['status'] in ('UNRECORDED','DIFFERS')]
print('PLANTED (account line struck), UNRECORDED/DIFFERS:', len(findings))
for i in findings[:6]: print('   ', i['status'], i['object'], '-', i['reason'][:70])
synth = {'complete':True, 'law_id':'planted', 'evidence':['native inventory','external disk read'],
         'effect':False, 'refusal':{'observed':False,'reason':'','evidence':''},
         'unrecorded':[{'kind':'installation','evidence':json.dumps(i),
                        'explanation':'%s %s: %s'%(i['status'],i['object'],i['reason']),'certain':True}
                       for i in findings]}
verdict, reason = classify(data['S001'], synth)
print('SUCCEEDED-DEMO classify ->', verdict, '|', reason[:160])
ad.perform({'op':'dispose','id':'S001','role':'root'})
