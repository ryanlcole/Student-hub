import json
import tempfile
import unittest
from pathlib import Path
from library import Library
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        p=Path(self.tmp.name)/"snapshot.json"
        base=dict(title="Practice",course="EET",rights="permitted",confirmed=True,enabled=True,demoApproved=True,basis="Original work I own",permissionRef="original test text",text="Ohm's law relates voltage and current.")
        p.write_text(json.dumps(dict(schema="student-hub-sources/2",sources=[
            dict(base,id="ok"),dict(base,id="off",enabled=False),
            dict(base,id="pending",rights="pending"),dict(base,id="unconfirmed",confirmed=False),dict(base,id="missing_basis",basis=""),dict(base,id="private_url",url="https://example.com/?token=sample"),dict(base,id="not_demo",demoApproved=False)])),encoding="utf-8")
        self.lib=Library(p)
    def test_gate(self):
        self.assertEqual([x["id"] for x in self.lib.list_sources()],["ok"])
        for k in ("off","pending","unconfirmed","missing","missing_basis","private_url","not_demo"):
            with self.assertRaises(ValueError): self.lib.read(k)
    def test_search(self):
        self.assertEqual(len(self.lib.search("voltage")),1)
        self.assertEqual(self.lib.search("voltage","eet"),[])
        self.assertEqual(self.lib.search("voltage","other"),[])
    def test_bounds(self):
        with self.assertRaises(ValueError): self.lib.read("ok",0,2001)
        with self.assertRaises(ValueError): self.lib.read("ok",-1)
    def test_citation(self):
        self.assertNotIn("text",self.lib.citation("ok"))
        self.assertNotIn("course",self.lib.citation("ok"))
        self.assertEqual(self.lib.ksas(), [])
    def test_malformed_and_old_snapshots(self):
        p=Path(self.tmp.name)/"invalid.json"
        for payload in (dict(schema="student-hub-sources/1",sources=[]), dict(schema="student-hub-sources/2",sources={}), dict(schema="student-hub-sources/2",sources=None)):
            p.write_text(json.dumps(payload),encoding="utf-8")
            with self.assertRaises(ValueError): Library(p)
    def test_untrusted_metadata(self):
        p=Path(self.tmp.name)/"metadata.json"
        base=dict(id="safe",title="Practice",rights="permitted",confirmed=True,enabled=True,demoApproved=True,basis="Original work I own",permissionRef="synthetic",text="Example",course="private",ksas=[{"name":"private"}])
        p.write_text(json.dumps(dict(schema="student-hub-sources/2",sources=[base,dict(base,id="bad",basis=[]),dict(base,id="bad2",title={})],ksas=[{"name":"private","type":"Skill"}])),encoding="utf-8")
        l=Library(p)
        self.assertEqual([s["id"] for s in l.list_sources()],["safe"])
        self.assertNotIn("course",l.citation("safe"))
        self.assertEqual(l.ksas(),[])
    def test_private_links_and_metadata(self):
        p=Path(self.tmp.name)/'private.json'
        base=dict(id='safe',title='Practice',rights='permitted',confirmed=True,enabled=True,demoApproved=True,basis='Original work I own',permissionRef='synthetic',text='literal a+b')
        records=[base,dict(base,id='loop',url='https://127.0.0.1/'),dict(base,id='local',url='https://host.local/'),dict(base,id='email',title='demo@example.org'),dict(base,id='secret',text='sample password')]
        p.write_text(json.dumps(dict(schema='student-hub-sources/2',sources=records)))
        l=Library(p)
        self.assertEqual([x['id'] for x in l.list_sources()],['safe'])
        self.assertEqual(len(l.search('a+b')),1)
        self.assertEqual(l.search('a.*b'),[])
        for args in [(True,1),(0,False),(0,1.5)]:
            with self.assertRaises(ValueError): l.read('safe',*args)
        with self.assertRaises(ValueError): l.search('a',limit=True)
if __name__=="__main__": unittest.main()
