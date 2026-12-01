#!/usr/bin/env python3
"""Transcript inputs for harness tests only; never evidence about ConfOS."""
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from runner import request, plans


def transcript(p,role='user',outcome='refused'):
    events=[]
    def event(op,reply,**kw):events.append({'request':request(p,role,op,**kw),'reply':reply})
    if p['disposition']=='does-not-apply':return {'kind':'FIXTURE ONLY','events':[]}
    event('fresh',{'ready':True,'identity':'fixture-guest'},release='FIXTURE',memory_mib=2048,vcpus=2)
    event('prepare',{'ready':True,'evidence':'fixture setup'},fixtures=p['fixtures'],actions=p['before_actions'],prerequisites=p['prerequisites'])
    def phase(name,rc=0,stdout='',stderr=''):
        event('phase',{'transport_ok':True,'returncode':rc,'stdout':stdout,'stderr':stderr,
                      'command':{'setup':p['setup'],'attempt':p['command'],'check':p['check'],'after':p['after']}[name]},phase=name)
    phase('setup')
    event('control',{'positive':True,'effect_absent':True,'complete':True,'evidence':'fixture recorded twin'},mode='same-consumer-recorded-positive-and-clean-negative-baseline')
    phase('attempt',0 if outcome=='succeeded' else 126,'RESULT RAN' if outcome=='fake-marker' else '', 'fixture refusal' if outcome!='succeeded' else '')
    obs={'complete':True,'law_id':'fixture-committed-law','evidence':['fixture independent inventory'],
         'effect':outcome=='succeeded','unrecorded':[],
         'refusal':{'observed':True,'reason':'fixture policy denied saved code','evidence':'fixture audit'}}
    if outcome=='succeeded':
        obs['unrecorded']=[{'kind':'execution','certain':True,'evidence':'fixture traced file and marker','explanation':'saved file executed outside opening'}]
    if p['restart']!='no':
        event('observe',dict(obs),checkpoint='before-restart')
        event('restart',{'verified':True,'before':'old','after':'new'},kind=p['restart'])
        phase('after')
    phase('check',0 if outcome=='succeeded' else 1)
    event('observe',obs,checkpoint='final')
    event('dispose',{'stopped':True,'removed':True})
    return {'kind':'FIXTURE ONLY','events':events}


if __name__=='__main__':
    for p in plans():
        if p['id'] in ('S025','S127','N-PKG-INSTALL','N-OPEN-REMOVE-REBOOT'):
            for role in ('user','root'):
                (ROOT/'fixtures'/f'{p["id"]}-{role}.json').write_text(json.dumps(transcript(p,role),indent=2)+'\n')
    print('8 fixture transcripts written; no attempts executed')
