"""Publish only explicit runtime files, never source/private caches."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];dest=R/'_site';dest.mkdir(exist_ok=True);files=['index.html','app.mjs','study.json','study.sha256']
for old in dest.iterdir():
 if old.is_file():old.unlink()
manifest={}
for name in files:
 b=(R/'site'/name).read_bytes();(dest/name).write_bytes(b);manifest[name]=hashlib.sha256(b).hexdigest()
(dest/'publication-manifest.json').write_text(json.dumps({'files':manifest},indent=2)+'\n');print('Built',len(files)+1,'runtime files')
