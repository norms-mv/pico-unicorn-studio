"""Exercise upload ordering and failure paths without USB or mpremote."""
import contextlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import deploy

class DeploymentTests(unittest.TestCase):
    def simulate(self, corrupt=False, fail_copy=False):
        calls=[]
        files={'/main.py':b'# previous launcher\n'}
        def run(args, **kwargs):
            self.assertEqual(args[:3],['mpremote','connect','test-port'])
            command=args[3:]; calls.append(command)
            output=''
            if command[0]=='exec' and 'os.listdir' in command[1]: output='["main.py"]\n'
            elif command[:2]==['fs','cp']:
                src,dst=command[2:]
                if src.startswith(':'):
                    value=files[src[1:]]
                    if corrupt and '/content/' in src: value=b'CORRUPTED'
                    Path(dst).write_bytes(value)
                else:
                    if fail_copy and '/content/' in dst: raise subprocess.CalledProcessError(1,args)
                    files[dst[1:]]=Path(src).read_bytes()
            elif command[0]=='exec' and 'os.rename' in command[1]: files['/main.py']=files['/main.pending.py']
            return subprocess.CompletedProcess(args,0,output,'')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for directory in ['device','content']: shutil.copytree(deploy.ROOT/directory,root/directory)
            with patch.object(deploy,'ROOT',root), patch.object(deploy.subprocess,'run',run), contextlib.redirect_stdout(io.StringIO()):
                if corrupt:
                    with self.assertRaises(RuntimeError): deploy.deploy('test-port')
                elif fail_copy:
                    with self.assertRaises(subprocess.CalledProcessError): deploy.deploy('test-port')
                else: deploy.deploy('test-port')
            backups=list((root/'backups').glob('*/main.py'))
            self.assertEqual(len(backups),1)
            self.assertEqual(backups[0].read_bytes(),b'# previous launcher\n')
        return calls,files
    def test_verified_activation(self):
        calls,files=self.simulate()
        self.assertEqual(calls[-1],['reset'])
        self.assertIn('os.rename',calls[-2][1])
        launcher=files['/main.py'].decode()
        compile(launcher,'main.py','exec')
        directory=launcher.split("os.chdir('")[1].split("')")[0]
        self.assertIn(directory+'/app.py',files)
        self.assertIn(directory+'/content/manifest.json',files)
    def test_corruption_does_not_activate(self):
        calls,files=self.simulate(corrupt=True)
        self.assertEqual(files['/main.py'],b'# previous launcher\n')
        self.assertNotIn(['reset'],calls)
    def test_interrupted_copy_does_not_activate(self):
        calls,files=self.simulate(fail_copy=True)
        self.assertEqual(files['/main.py'],b'# previous launcher\n')
        self.assertNotIn(['reset'],calls)
