import sys
from pathlib import Path
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from review import score,prepare,WEIGHTS


class Review(unittest.TestCase):
    def setUp(self):
        self.record={k:dict(points=v,evidence='synthetic fixture') for k,v in WEIGHTS.items()}
        self.record.update(security_ok=True,license_ok=True,privacy_ok=True)

    def test_eliminatory(self):
        self.assertEqual(score(self.record),(100,'Elite'))
        self.record['privacy_ok']=False
        self.assertEqual(score(self.record),(None,'Rejected'))

    def test_evidence(self):
        self.record['docs']['evidence']=''
        with self.assertRaises(ValueError):
            score(self.record)

    def test_draft(self):
        self.record.update(name='fixture-only',license='MIT',own_work=True,
                           description='Synthetic example',steps='A',example='B',
                           validation='C',limits='D',origin='E')
        with tempfile.TemporaryDirectory() as d:
            prepare(self.record,Path(d))
            self.assertTrue((Path(d)/'fixture-only/SKILL.md').is_file())
            self.record['name']='threejs-engineering'
            with self.assertRaises(ValueError):
                prepare(self.record,Path(d))
