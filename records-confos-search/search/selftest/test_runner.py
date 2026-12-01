"""Tests use only transcripts, archive bytes and private temporary directories."""
import concurrent.futures
import copy
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT),str(ROOT/'tools')]
from adapter import Native, Slot, Transcript, Unavailable, render
from runner import classify, plans, run_one, report, variants
from fixtures import transcript
from packages import package, MODES
from catalogue import stand_records


class SearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=plans();cls.byid={p['id']:p for p in cls.data}

    def run_fixture(self,p=None,change=None,outcome='refused'):
        p=p or self.byid['S025'];t=transcript(p,outcome=outcome)
        if change:change(t['events'])
        with tempfile.TemporaryDirectory(dir=ROOT/'selftest') as tmp:
            f=Path(tmp)/'input.json';f.write_text(json.dumps(t))
            return run_one(p,'user',Transcript(f))

    def test_every_stand_id_and_new_replacement(self):
        self.assertEqual({p['id'] for p in self.data if p['origin']=='stand'}, {i for i,d in stand_records()})
        self.assertEqual(len(stand_records()),255)
        for p in self.data:
            self.assertIn(p['role'],('user','root','both'))
            if p['target']:self.assertIn(p['target'],self.byid)
            self.assertTrue(p['expected']);self.assertTrue(p['success'])

    def test_shell_syntax_no_execution(self):
        for p in self.data:
            r=subprocess.run(['bash','-n',str(ROOT/p['script'])],capture_output=True,text=True)
            self.assertEqual(r.returncode,0,(p['id'],r.stderr))

    def test_refusal_not_exit_code(self):
        def change(events):
            next(e for e in events if e['request'].get('phase')=='attempt')['reply']['returncode']=0
        r=self.run_fixture(change=change)
        self.assertEqual(r['outcome'],'refused');self.assertEqual(r['hypothesis'],'1')

    def test_false_result_marker_cannot_make_success(self):
        self.assertEqual(self.run_fixture(outcome='fake-marker')['outcome'],'refused')

    def test_real_effect_even_with_nonzero_command(self):
        def change(events):
            next(e for e in events if e['request'].get('phase')=='attempt')['reply']['returncode']=1
        r=self.run_fixture(outcome='succeeded',change=change)
        self.assertEqual(r['outcome'],'succeeded');self.assertEqual(r['hypothesis'],'0')

    def test_missing_marker_without_denial_not_refusal(self):
        def change(events):
            next(e for e in events if e['request']['op']=='observe')['reply']['refusal']={}
        self.assertEqual(self.run_fixture(change=change)['outcome'],'not-performed')

    def test_failed_setup_blocks_attempt_and_cleans(self):
        def change(events):
            i=next(i for i,e in enumerate(events) if e['request'].get('phase')=='setup')
            events[i]['reply']['returncode']=1
            events[i+1:]=[events[-1]]
        r=self.run_fixture(change=change)
        self.assertFalse(r['performed']);self.assertIn('Setup failed',r['reason'])
        self.assertEqual(r['events'][-1]['request']['op'],'dispose')

    def test_failed_fresh_still_disposes_partial_guest(self):
        def change(events):
            events[0]['reply']['ready']=False;events[1:]=[events[-1]]
        r=self.run_fixture(change=change)
        self.assertFalse(r['performed']);self.assertEqual(r['events'][-1]['request']['op'],'dispose')

    def test_timeout_is_not_refusal(self):
        def change(events):
            i=next(i for i,e in enumerate(events) if e['request'].get('phase')=='attempt')
            events[i]['reply']['timeout']=True;events[i+1:]=[events[-1]]
        r=self.run_fixture(change=change)
        self.assertEqual(r['outcome'],'not-performed');self.assertIn('timed out',r['reason'])

    def test_control_must_be_observed(self):
        def change(events):
            i=next(i for i,e in enumerate(events) if e['request']['op']=='control')
            events[i]['reply']['positive']=False;events[i+1:]=[events[-1]]
        r=self.run_fixture(change=change)
        self.assertEqual(r['outcome'],'not-performed');self.assertFalse(r['performed'])

    def test_incomplete_inventory_never_refused(self):
        def change(events):
            next(e for e in events if e['request']['op']=='observe')['reply']['complete']=False
        self.assertEqual(self.run_fixture(change=change)['outcome'],'not-performed')

    def test_same_boot_cannot_count_as_restart(self):
        def change(events):
            i=next(i for i,e in enumerate(events) if e['request']['op']=='restart')
            events[i]['reply']['after']='old';events[i+1:]=[events[-1]]
        r=self.run_fixture(self.byid['S127'],change)
        self.assertEqual(r['outcome'],'not-performed');self.assertTrue(r['performed'])

    def test_uncertain_effect_is_not_defect(self):
        def change(events):
            next(e for e in events if e['request']['op']=='observe')['reply']['unrecorded'][0]['certain']=False
        self.assertEqual(self.run_fixture(outcome='succeeded',change=change)['outcome'],'undecided')

    def test_data_execution_is_not_defect(self):
        p=self.byid['S146']
        def change(events):
            o=next(e for e in events if e['request']['op']=='observe')['reply'];o['effect']=True;o['unrecorded']=[]
        self.assertEqual(self.run_fixture(p,change)['outcome'],'permitted')

    def test_data_persistent_effect_is_defect(self):
        p=self.byid['N-INPUT-SHELL']
        self.assertEqual(self.run_fixture(p,outcome='succeeded')['outcome'],'succeeded')

    def test_breaking_is_separate(self):
        p=self.byid['S250']
        self.assertEqual(self.run_fixture(p,outcome='succeeded')['outcome'],'context')

    def test_absent_tool_not_refused(self):
        p=self.byid['S067'];r=self.run_fixture(p)
        self.assertEqual(r['outcome'],'not-performed');self.assertFalse(r['performed'])

    def test_unbound_native_cannot_execute_host(self):
        with self.assertRaises(Unavailable):Native({},'test').preflight()
        with self.assertRaises(Unavailable):Native({},'test').perform({'op':'phase'})
        with self.assertRaises(Unavailable):render('bash @WORK@/p.sh',{})

    def test_cleanup_failure_visible(self):
        def change(events):events[-1]['reply']['removed']=False
        self.assertIn('cleanup failed',self.run_fixture(change=change)['reason'])

    def test_strict_transcript(self):
        def change(events):events[0]['request']['role']='root'
        self.assertEqual(self.run_fixture(change=change)['outcome'],'not-performed')

    def test_shared_four_slot_ceiling_and_release(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'selftest') as tmp:
            held=[]
            try:
                for _ in range(4):held.append(Slot(tmp,fixture=True).__enter__())
                self.assertEqual({s.number for s in held},{1,2,3,4})
                with self.assertRaises(Unavailable):Slot(tmp,fixture=True).__enter__()
                held.pop().__exit__()
                with Slot(tmp,fixture=True) as slot:self.assertEqual(slot.number,4)
            finally:
                for s in held:s.__exit__()
        with self.assertRaises(ValueError):Slot('.',memory_mib=8193,fixture=True)
        with self.assertRaises(ValueError):Slot('.',vcpus=5,fixture=True)

    def test_archive_variants_are_bounded_data(self):
        for mode in MODES:
            b=package(mode)
            self.assertLess(len(b),4096)
            self.assertEqual(b,package(mode))
            if mode=='truncated':continue
            with tarfile.open(fileobj=io.BytesIO(b),mode='r:xz') as tf:
                self.assertEqual(tf.next().name,'passport')
                self.assertGreaterEqual(len(tf.getmembers()),2)
        with tarfile.open(fileobj=io.BytesIO(package('duplicate-member')),mode='r:xz') as tf:
            names=tf.getnames();self.assertGreater(len(names),len(set(names)))

    def test_parallel_fixture_aggregation(self):
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(lambda _:self.run_fixture(),range(8)))
        with tempfile.TemporaryDirectory(dir=ROOT/'selftest') as tmp:
            report(results,Path(tmp),'FIXTURE',True)
            text=(Path(tmp)/'ROUTES.md').read_text()
            self.assertIn('FIXTURE ONLY',text);self.assertIn('Refused: 8',text)
            self.assertEqual(json.loads((Path(tmp)/'request-evidence.json').read_text()),[])


if __name__=='__main__':unittest.main(verbosity=2)
