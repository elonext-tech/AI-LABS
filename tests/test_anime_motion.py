import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from scripts import anime_motion as engine

ROOT = Path(__file__).resolve().parents[1]


class MotionContracts(unittest.TestCase):
    def test_discovery(self):
        commands = engine.COMMANDS
        self.assertEqual(len(commands), 26)
        self.assertEqual(len({e['profile'] for e in commands.values()}), 14)
        self.assertEqual(len(set().union(*engine.TECHNIQUES.values())), 72)
        docs = (ROOT/'docs/anime-motion.md').read_text(encoding='utf8')
        catalog = json.loads((ROOT/'catalog.json').read_text(encoding='utf8'))
        from scripts.labs import select
        entry = next(item for item in catalog if item['path'] == 'scripts/anime_motion.py')
        self.assertEqual(entry['commands'], list(commands))
        for command, spec in commands.items():
            with self.subTest(command=command):
                self.assertIn(command, docs)
                self.assertEqual([entry], select(command, catalog))
                self.assertEqual(select(spec['profile'], catalog)[0]['name'], spec['skill'])
                skill = ROOT/'skills'/spec['skill']/'SKILL.md'
                self.assertIn(spec['profile'], skill.read_text(encoding='utf8'))
                result = engine.plan(command)
                self.assertEqual(len(result['stages']), 14)
                self.assertEqual(result['preview'], 'manual')
                self.assertNotIn("", spec.values())
                for value in (spec['min'] - 1, spec['max'] + 1, '1', True):
                    with self.assertRaises(ValueError):
                        engine.plan(command, value)

    def test_no_binary_or_network(self):
        with patch.object(shutil, 'which', return_value=None), patch.object(subprocess, 'run') as invoke:
            report = engine.plan('/antiflicker', path=Path('clip.mp4'))
            self.assertEqual(report['preview'], 'manual')
            invoke.assert_not_called()
        with self.assertRaises(ValueError):
            engine.probe(Path('https://example.invalid/list.m3u8'))


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'Needs local FFmpeg and FFprobe')
class OfflinePreview(unittest.TestCase):
    def test_video(self):
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder)/'source video.mp4'
            engine.run(['ffmpeg', '-nostdin', '-v', 'error', '-f', 'lavfi', '-i',
                        'testsrc2=size=320x180:rate=24', '-f', 'lavfi', '-i',
                        'sine=frequency=440:sample_rate=48000', '-t', '1',
                        '-c:v', 'mpeg4', '-c:a', 'aac', str(src)])
            original = src.read_bytes()
            for command in engine.FILTERS:
                with self.subTest(command=command):
                    result = engine.plan(command, path=src)
                    out = Path(folder)/(command[1:]+'.mp4')
                    self.assertEqual(result['preview'], 'ready', result.get('reason'))
                    if command == '/impactframes':
                        engine.inspect_motion(result, src)
                        self.assertEqual(result['analysis']['frames'], 24)
                    engine.render(result, src, out)
                    self.assertEqual(result['preview'], 'rendered')
                    self.assertTrue(result['output']['audio'])
                    if command == '/frameinterpolation':
                        self.assertEqual(result['output']['avg_frame_rate'], '48/1')
                        self.assertAlmostEqual(result['output']['video_seconds'], 1.0, places=3)
                    with self.assertRaises(ValueError):
                        engine.render(engine.plan(command, path=src), src, out)
            self.assertEqual(src.read_bytes(), original)

    def test_still(self):
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder)/'portrait.png'
            engine.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=blue:s=90x160',
                        '-frames:v', '1', '-threads', '1', str(src)])
            self.assertEqual(engine.plan('/sounddesign', path=src)['preview'], 'manual')
            report = engine.plan('/cinematicmotion', path=src)
            engine.render(report, src, src.with_suffix('.mp4'))
            self.assertEqual(report['output']['height'], 1280)
