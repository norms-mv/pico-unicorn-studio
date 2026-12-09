import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'device'),str(ROOT/'tools')]
from player import Player, Debouncer
from hardware import Display
from validate import validate
from build_content import build

def load(name): return json.loads((ROOT/'content'/name).read_text())
def player(): return Player(load('manifest.json')['animations'],load)
class StudioTests(unittest.TestCase):
    def test_content(self): self.assertEqual(len(validate()['animations']),7)
    def test_reproducible_art(self):
        manifest,data=build()
        self.assertEqual(manifest,load('manifest.json'))
        for key,value in data.items(): self.assertEqual(value,load(key+'.json'))
    def test_auto_boundary(self):
        p=player(); d=p.animation['duration_ms']; n=len(p.animation['frames'])*p.entries[0]['loops']
        p.step(d*n-1); self.assertEqual(p.index,0)
        p.step(1); self.assertEqual((p.index,p.frame_index),(1,0))
    def test_individual(self):
        p=player(); p.action('Y'); p.step(100000)
        self.assertEqual(p.index,0)
    def test_controls(self):
        p=player(); p.action('B'); self.assertEqual(p.index,6)
        p.action('A'); self.assertEqual(p.index,0)
        for v in [.65,1,.1,.35]: p.action('X'); self.assertEqual(p.brightness,v)
    def test_debounce(self):
        b=Debouncer()
        self.assertFalse(b.update(True,5)); self.assertFalse(b.update(False,5))
        self.assertFalse(b.update(True,5)); self.assertTrue(b.update(True,35))
        self.assertFalse(b.update(True,100)); self.assertFalse(b.update(False,5))
        self.assertFalse(b.update(False,35)); self.assertFalse(b.update(True,5))
        self.assertTrue(b.update(True,35))
    def test_pixels(self):
        p=player(); p.brightness=0
        self.assertEqual(list(p.pixels()),[(0,0,0)]*112)
    def test_adapter(self):
        class Driver:
            BUTTON_A=0
            def get_width(self): return 16
            def get_height(self): return 7
            def set_pixel(self,*args): calls.append(args)
            def is_pressed(self,key): return key==0
        class Modern: PicoUnicorn=Driver
        calls=[]; d=Display(Modern); d.draw([(1,2,3)]*112)
        self.assertEqual(calls[-1],(15,6,1,2,3)); self.assertTrue(d.pressed('A'))
        old=Driver(); old.init=lambda:None
        self.assertEqual(Display(old).driver,old)
        old.get_width=lambda:17
        with self.assertRaises(ValueError): Display(old)
    def test_invalid_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            dst=Path(tmp)
            for f in (ROOT/'content').glob('*.json'): (dst/f.name).write_bytes(f.read_bytes())
            data=load('rudolph.json'); data['frames'][0]='f'*112
            (dst/'rudolph.json').write_text(json.dumps(data))
            with self.assertRaises(AssertionError): validate(dst)
    def test_deploy_dry_run(self):
        r=subprocess.run([sys.executable,str(ROOT/'tools/deploy.py'),'--port','not-a-device','--dry-run'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr); self.assertIn('no USB access',r.stdout)
    def test_browser_parity(self):
        # Node emits the same deterministic action trace as the Python engine.
        actual=json.loads(subprocess.check_output(['node','tests/parity.js'],cwd=ROOT,text=True))
        p=player(); expected=[]
        for i in range(400):
            if i%37==0: p.action('X')
            if i%71==0: p.action('Y')
            if i%53==0: p.action('B')
            if i%97==0: p.action('A')
            p.step(137)
            expected.append([p.index,p.frame_index,p.cycles,p.elapsed,p.brightness,p.automatic,list(map(list,p.pixels()))])
        self.assertEqual(actual,expected)
if __name__=='__main__': unittest.main()
