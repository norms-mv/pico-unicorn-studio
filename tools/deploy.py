"""Verified staged upload. Does not flash firmware. Dry-run never opens USB."""
import argparse
import hashlib
import json
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path
from validate import ROOT, validate

def deploy(port, dry_run=False):
    validate()
    files={f.name:f for f in (ROOT/'device').glob('*.py') if f.name!='main.py'}
    files.update({'content/'+f.name:f for f in (ROOT/'content').glob('*.json')})
    digest=hashlib.sha256()
    for name,path in sorted(files.items()): digest.update(name.encode()+path.read_bytes())
    release='pus_'+digest.hexdigest()[:12]
    launcher=("import os, sys\nos.chdir('/"+release+"')\nsys.path.insert(0, '/"+release+"')\nfrom app import run\nrun()\n")
    if dry_run:
        print('DRY RUN: no USB access. Target:',port,'Release:',release)
        for name,path in sorted(files.items()): print(name,path.stat().st_size,'bytes')
        print('Check hardware; back up main.py; upload; read back; switch launcher; reset.')
        return
    def remote(*args):
        return subprocess.run(['mpremote','connect',port,*args],check=True,capture_output=True,text=True).stdout
    # A fresh VM prevents stale modules after a prior mpremote session.
    remote('soft-reset','exec',"import os; os.chdir('/'); import picounicorn; u=picounicorn.PicoUnicorn() if hasattr(picounicorn,'PicoUnicorn') else picounicorn; u.init() if hasattr(u,'init') else None; assert (u.get_width(),u.get_height()) == (16,7); print('Pico Unicorn OK')")
    backup=ROOT/'backups'/datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup.mkdir(parents=True)
    names=json.loads(remote('exec',"import os,json; print(json.dumps(os.listdir('/')))" ).strip())
    if 'main.py' in names: remote('fs','cp',':/main.py',str(backup/'main.py'))
    (backup/'deployment.json').write_text(json.dumps({'port':port,'release':release,'previous_main':'main.py' in names},indent=2))
    # Never alter the active release, even when reinstalling identical content.
    release += '_'+datetime.now().strftime('%H%M%S%f')
    launcher=launcher.replace(digest.hexdigest()[:12],release[4:])
    remote('fs','mkdir',':/'+release)
    remote('fs','mkdir',':/'+release+'/content')
    with tempfile.TemporaryDirectory() as tmp:
        check=Path(tmp)/'readback'
        for name,path in sorted(files.items()):
            target=':/'+release+'/'+name
            remote('fs','cp',str(path),target)
            remote('fs','cp',target,str(check))
            if check.read_bytes()!=path.read_bytes(): raise RuntimeError('Readback mismatch: '+name)
        launch=Path(tmp)/'main.py'; launch.write_text(launcher)
        remote('fs','cp',str(launch),':/main.pending.py')
        remote('fs','cp',':/main.pending.py',str(check))
        if check.read_bytes()!=launch.read_bytes(): raise RuntimeError('Launcher readback mismatch')
        remote('exec',"import os; os.rename('/main.pending.py','/main.py')")
    print('Verified upload. Previous launcher backup:',backup)
    remote('reset')
    print('Reset requested. Verify display and buttons on the physical device.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',required=True,help='Explicit /dev/cu.usbmodem… or id:serial')
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    deploy(args.port,args.dry_run)
