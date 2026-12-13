import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from check import validate
from guard import history, inspect


class History(unittest.TestCase):
    def test_deleted_secret_still_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                subprocess.run(['git', '-C', repo, '-c', 'user.name=CI', '-c',
                                'user.email=ci@example.org', *args], check=True,
                               stdout=subprocess.DEVNULL)
            git('init', '-q')
            (repo/'a.txt').write_text('clean')
            git('add', 'a.txt')
            git('commit', '-qm', 'clean')
            self.assertEqual(history(repo), {})
            fake = 'AKIA' + 'Z' * 16  # synthetic, matches the pattern only
            (repo/'a.txt').write_text(fake)
            (repo/'.env').write_text('X=1')
            git('add', '-f', 'a.txt', '.env')
            git('commit', '-qm', 'leak')
            (repo/'a.txt').write_text('clean again')
            git('rm', '-q', '--cached', '.env')
            git('add', 'a.txt')
            git('commit', '-qm', 'remove')
            self.assertEqual(inspect(repo), {})
            found = history(repo)
            self.assertEqual(found['history-credential-pattern'], 1)
            self.assertEqual(found['history-private-path'], 1)


class Library(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.git('init', '-q')
        self.items = json.loads((ROOT / 'catalog.json').read_text())

    def git(self, *args):
        subprocess.run(['git', '-C', self.repo, *args], check=True)

    def stage(self, name, content=b'hello'):
        file = self.repo / name
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_bytes(content)
        self.git('add', '-f', name)
        return file

    def test_clean(self):
        self.stage('readme.md')
        self.assertFalse(inspect(self.repo))

    def test_index_not_worktree(self):
        self.stage('notes', b'ghp_' + b'A'*36).write_text('clean')
        self.assertEqual(inspect(self.repo)['credential-pattern'], 1)

    def test_privacy(self):
        self.stage('config/.env.prod')
        self.stage('android/key.jks')
        self.assertEqual(inspect(self.repo)['private-path'], 2)

    def test_product(self):
        self.stage('skills/demo/SKILL.md')
        self.assertFalse(inspect(self.repo))
        self.assertTrue(inspect(self.repo, True))

    def test_symlink(self):
        (self.repo/'link').symlink_to('missing')
        self.git('add','link')
        self.assertEqual(inspect(self.repo)['unsupported-entry'], 1)

    def test_binary(self):
        self.stage('data', b'a\0b')
        self.assertTrue(inspect(self.repo))

    def test_size(self):
        self.stage('big', b'x'*(4194304+1))
        self.assertEqual(inspect(self.repo)['manual-review'], 1)

    def test_catalog(self):
        validate(self.items)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate(self.items*2)

    def test_invalid_metadata(self):
        for k, v in [('path','../example'),('license',''),('status','Ready'),('description',{'en':'test'})]:
            with self.subTest(k=k), self.assertRaises(ValueError):
                validate([dict(self.items[0], **{k:v}), *self.items[1:]])
