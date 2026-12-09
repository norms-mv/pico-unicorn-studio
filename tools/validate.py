"""Validate the portable v1 animation contract before installation."""
import json
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def validate(root=ROOT/'content'):
    manifest=json.loads((root/'manifest.json').read_text())
    assert manifest['schema']==1
    assert manifest['animations'], 'Empty collection'
    ids=set()
    for entry in manifest['animations']:
        assert re.fullmatch(r'[a-z0-9_-]+',entry['id'])
        assert entry['id'] not in ids; ids.add(entry['id'])
        assert entry['file']==entry['id']+'.json'
        assert isinstance(entry['loops'],int) and 1<=entry['loops']<=100
        data=json.loads((root/entry['file']).read_text())
        assert data['schema']==1 and (data['width'],data['height'])==(16,7)
        assert isinstance(data['duration_ms'],int) and 20<=data['duration_ms']<=10000
        assert 1<=len(data['palette'])<=16
        assert all(re.fullmatch(r'[0-9a-fA-F]{6}',v) for v in data['palette'])
        assert 1<=len(data['frames'])<=512
        for frame in data['frames']:
            assert len(frame)==112 and re.fullmatch(r'[0-9a-f]+',frame)
            assert all(int(v,16)<len(data['palette']) for v in frame)
    return manifest
if __name__=='__main__':
    m=validate(); print('Valid:',len(m['animations']),'animations, schema 1')
