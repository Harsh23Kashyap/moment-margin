from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1]
for p,sha in json.loads((R/'SCIENTIFIC_SEALS.json').read_text()).items():assert hashlib.sha256((R/p).read_bytes()).hexdigest()==sha,p
print('All13 original scientific seals unchanged')
