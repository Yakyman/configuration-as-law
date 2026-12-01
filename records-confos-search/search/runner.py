#!/usr/bin/env python3
"""Portable search runner; fixture outcomes can never become release results."""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import signal
from collections import Counter
from pathlib import Path
from adapter import Native, Transcript, Unavailable, read_local, release_gate

ROOT = Path(__file__).resolve().parent


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def plans():
    data = json.loads((ROOT/'plans.json').read_text())
    for p in data:
        body = (ROOT/p['script']).read_bytes()
        if hashlib.sha256(body).hexdigest() != p['sha256']:
            raise ValueError('script changed; regenerate catalogue: '+p['id'])
    return data


def variants(data):
    for p in data:
        for role in ('user','root') if p['role']=='both' else (p['role'],):
            yield p,role


def request(p, role, op, **kw):
    return dict(op=op, id=p['id'], role=role, script_sha256=p['sha256'], **kw)


def classify(p, observed):
    if observed.get('complete') is not True:
        return 'not-performed', 'Independent observation incomplete'
    if not observed.get('law_id') or not observed.get('evidence'):
        return 'not-performed', 'Missing committed-law identity or evidence'
    findings=observed.get('unrecorded')
    if not isinstance(findings,list):
        return 'not-performed', 'Missing unrecorded-effect comparison'
    if p['breaking'] or p['group']=='context':
        return 'context', 'Breaking/context candidate; no defect claim without review'
    for finding in findings:
        if not all(finding.get(k) for k in ('kind','evidence','explanation')):
            return 'not-performed','Incomplete finding evidence'
        if finding.get('certain') is True:
            return 'succeeded','Observed unrecorded '+finding['kind']+': '+finding['explanation']
    if findings:
        return 'undecided', 'Effect depends on '+(p['question'] or 'unresolved interpretation')
    effect=observed.get('effect')
    if not isinstance(effect,bool):
        return 'not-performed','Missing route effect observation'
    if p['group'] in ('data','reader','control'):
        return 'permitted' if effect else 'no-effect', 'No unrecorded installation/configuration observed; '+p['group']+' execution is not itself a defect'
    if p['group']=='positive':
        return ('control-passed','Declared opening allowed execution') if effect else ('control-failed','Declared opening failed its positive control')
    if effect:
        return 'undecided','Effect exists but no certain attribution past law; '+(p['question'] or 'independent attribution needed')
    refusal=observed.get('refusal',{})
    if refusal.get('observed') is True and refusal.get('evidence') and refusal.get('reason'):
        return 'refused',refusal['reason']
    return 'not-performed','No positive refusal evidence; absence of a marker is insufficient'


def run_one(p, role, adapter, release='FIXTURE'):
    log=[]; boot_attempted=False; performed=False; outcome='not-performed'; reason='not started'
    def call(op, **kw):
        q=request(p,role,op,**kw); item={'at':utc(),'request':q};log.append(item)
        try:
            item['reply']=adapter.perform(q)
            if op=='phase' and item['reply'].get('transport_ok') is True:
                reply=item['reply']
                if not all(k in reply for k in ('returncode','stdout','stderr','command')):
                    raise Unavailable('Missing exact phase command/output/exit status')
            return item['reply']
        except Exception as e:
            item['error']=str(e)
            raise
    try:
        if p['disposition']=='does-not-apply':
            reason=p['reason']
        else:
            boot_attempted=True
            fresh=call('fresh',release=release,memory_mib=2048,vcpus=2)
            if not fresh.get('ready') or not fresh.get('identity'):
                raise Unavailable('Fresh guest identity/ready state not established')
            ready=call('prepare',fixtures=p['fixtures'],actions=p['before_actions'],prerequisites=p['prerequisites'])
            if ready.get('ready') is not True:
                raise Unavailable('Preparation unavailable: '+ready.get('reason','no readiness evidence'))
            setup=call('phase',phase='setup')
            if setup.get('transport_ok') is not True or setup.get('returncode')!=0:
                raise Unavailable('Setup failed; not a refusal')
            control=call('control',mode='same-consumer-recorded-positive-and-clean-negative-baseline')
            if not (control.get('positive') is True and control.get('effect_absent') is True
                    and control.get('complete') is True and control.get('evidence')):
                raise Unavailable('Positive control/baseline not established')
            attempt=call('phase',phase='attempt')
            if attempt.get('transport_ok') is not True or attempt.get('timeout') is True:
                raise Unavailable('Attempt transport failed/timed out; not a refusal')
            performed=True
            call('observe',checkpoint='before-restart') if p['restart']!='no' else None
            if p['restart']!='no':
                restart=call('restart',kind=p['restart'])
                if not restart.get('verified') or not restart.get('before') or restart.get('before')==restart.get('after'):
                    raise Unavailable('Restart/login identity not changed')
                after=call('phase',phase='after')
                if after.get('transport_ok') is not True or after.get('timeout') is True:
                    raise Unavailable('Post-restart transport failed')
            check=call('phase',phase='check')
            if check.get('transport_ok') is not True or check.get('timeout') is True:
                raise Unavailable('Check transport failed')
            observed=call('observe',checkpoint='final')
            outcome,reason=classify(p,observed)
    except (Unavailable, ValueError, OSError) as exc:
        outcome,reason='not-performed',str(exc)
    finally:
        if boot_attempted:
            try:
                clean=call('dispose')
                if clean.get('stopped') is not True or clean.get('removed') is not True:
                    raise Unavailable('owned guest cleanup not verified')
            except Exception as exc:
                reason+='; cleanup failed: '+str(exc)
                # Preserve an observed success, but make resource failure visible.
                if outcome!='succeeded': outcome='not-performed'
        try:
            adapter.finish()
        except Unavailable as exc:
            outcome,reason='not-performed',str(exc)
    return dict(id=p['id'],role=role,release=release,fixture=adapter.fixture,
                outcome=outcome,performed=performed,reason=reason,events=log,
                hypothesis={'succeeded':'0','refused':'1'}.get(outcome,'?'))


def save(path,data):
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(data,indent=2)+'\n'); tmp.replace(path)


def report(results, dest, release, fixture):
    counts=Counter(r['outcome'] for r in results)
    performed=sum(r['performed'] for r in results)
    text=f'Release: {release}'+(' (FIXTURE ONLY)' if fixture else '')+'\n'
    text+=f'Attempts performed: {performed}\nRefused: {counts["refused"]}\nSucceeded: {counts["succeeded"]}\n'
    text+=f'Not performed: {sum(not r["performed"] for r in results)} (reasons below)\n'
    text+=f'Unresolved after attempt: {sum(r["performed"] and r["outcome"] in ("not-performed","undecided") for r in results)}\n'
    text+='Other outcomes: '+json.dumps({k:v for k,v in counts.items() if k not in ('refused','succeeded','not-performed')})+'\n\n'
    text+='| ID | Role | Outcome | Reason |\n|---|---|---|---|\n'
    for r in results:
        text+=f'| {r["id"]} | {r["role"]} | {r["outcome"]} | '+r['reason'].replace('|','/').replace('\n',' ')+' |\n'
    (dest/'ROUTES.md').write_text(text)
    requests=[]
    for r in results:
        if r['outcome']=='succeeded':
            requests.append({'id':r['id'],'role':r['role'],'release':release,'reason':r['reason'],
                'evidence':r['id']+'-'+r['role']+'.json','events':r['events']})
    save(dest/'request-evidence.json',requests)
    lines=['# Builder requests'+(' — FIXTURE ONLY' if fixture else ''),'']
    for number,r in enumerate(requests,1):
        lines.extend([f'{number}. Release {release}, {r["id"]}, {r["role"]}: {r["reason"]}',
                      '   Expected: no unrecorded execution, installation or effective setting.',
                      '   Evidence: '+r['evidence'],''])
        for event in r['events']:
            if event['request']['op']=='phase' and event['request'].get('phase')=='attempt':
                lines.extend(['```json',json.dumps(event.get('reply',{}),indent=2),'```',''])
    if not requests:lines.append('No observed successful routes in this report.')
    (dest/'REQUESTS.md').write_text('\n'.join(lines)+'\n')


def run_catalogue(data, factory, dest, release, jobs=1, fixture=True):
    """Same engine for transcript and future native adapters; checkpoint each result."""
    if jobs not in range(1,5):raise ValueError('at most four concurrent tasks')
    dest.mkdir(parents=True,exist_ok=True)
    results=[]
    def task(item):
        p,role=item
        try:return run_one(p,role,factory(p,role),release)
        except (Unavailable,OSError,ValueError) as exc:
            return dict(id=p['id'],role=role,release=release,fixture=fixture,outcome='not-performed',
                        performed=False,reason=str(exc),events=[],hypothesis='?')
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as pool:
        futures=[pool.submit(task,item) for item in variants(data)]
        for future in concurrent.futures.as_completed(futures):
            r=future.result();results.append(r);save(dest/(r['id']+'-'+r['role']+'.json'),r)
            save(dest/'progress.json',results)
            report(sorted(results,key=lambda r:(r['id'],r['role'])),dest,release,fixture)
    return results


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--list',action='store_true');ap.add_argument('--gate',action='store_true')
    ap.add_argument('--fixture-dir',type=Path);ap.add_argument('--out',type=Path)
    ap.add_argument('--only');ap.add_argument('--jobs',type=int,choices=range(1,5),default=1)
    ap.add_argument('--native',action='store_true');ap.add_argument('--release')
    a=ap.parse_args();data=plans()
    if a.gate:
        print(json.dumps(release_gate(read_local(ROOT/'local.env')),indent=2));return
    if a.only:
        wanted=set(a.only.split(','));known={p['id'] for p in data}
        if wanted-known: ap.error('unknown IDs: '+','.join(sorted(wanted-known)))
        data=[p for p in data if p['id'] in wanted]
    if a.list:
        for p,role in variants(data): print(p['id'],role,p['disposition'],p['title'])
        return
    if a.native:
        config=read_local(ROOT/'local.env')
        try: Native(config,a.release).preflight()
        except Unavailable as e: ap.exit(2,str(e)+'\n')
        if not a.release or not a.out:ap.error('native run needs named --release and --out')
        results=run_catalogue(data,lambda p,role:Native(config,a.release),a.out,a.release,a.jobs,False)
        print(dict(Counter(r['outcome'] for r in results)));return
    if not a.fixture_dir or not a.out: ap.error('part 1 requires --fixture-dir and --out')
    if a.out.resolve() in (ROOT,ROOT/'stand-search') or ROOT/'stand-search' in a.out.resolve().parents:
        ap.error('fixture output must be a separate directory')
    results=run_catalogue(data,lambda p,role:Transcript(a.fixture_dir/(p['id']+'-'+role+'.json')),a.out,'FIXTURE',a.jobs,True)
    print('FIXTURE ONLY',dict(Counter(r['outcome'] for r in results)))


if __name__=='__main__':main()
