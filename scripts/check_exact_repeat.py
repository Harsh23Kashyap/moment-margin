"""Report strict byte repeat against registered first outputs; retain differences."""
from pathlib import Path
import json,hashlib,sys
R=Path(__file__).resolve().parents[1];fresh=Path(sys.argv[1]);rows=[]
for name in ['study.json','summary.json','sufficient-statistics.npz','first128-noise.npz']:
 a=(R/'analysis'/name).read_bytes();b=(fresh/name).read_bytes();rows.append({'path':name,'bytes_equal':a==b,'saved_sha256':hashlib.sha256(a).hexdigest(),'fresh_sha256':hashlib.sha256(b).hexdigest()})
report={'passed':all(r['bytes_equal'] for r in rows),'scope':'Strict byte repeat; platform variation is retained, not silently normalized.','files':rows};(fresh/'EXACT_REPEAT.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2));sys.exit(0 if report['passed'] else 1)
