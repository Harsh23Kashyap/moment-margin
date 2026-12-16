from pathlib import Path
import hashlib,json,sys
import numpy as np,scipy
from bounds import source_radius,weights
R=Path(__file__).resolve().parents[1]
spec=json.loads((R/'INPUT_SPEC.json').read_text());phi=(spec['sigma']*spec['C']/spec['B'])**2
radius=source_radius(.999,10000,phi,.05)
assert abs(radius-5.933e-9)/5.933e-9<.001
for t in spec['checkpoints']:
 w=weights(spec['beta2'],t);assert abs(float(w.sum())-1)<1e-12
 # A deterministic algebra identity, not a coverage experiment.
 z=np.full(t,2.0);g=.01
 lhs=float(w@((g+z)**2)-g*g-4)
 rhs=float(2*g*(w@z)+w@(z*z-4))
 assert abs(lhs-rhs)<1e-12
report={'passed':True,'source_Table3_T10000_radius':radius,'expected_rounded_source':5.933e-9,'source_scope':'arXiv2312.14334v1 displayed main Proposition3 factor4','weights_normalized':True,'deterministic_expansion_checked':True,'no_random_coverage_outcomes':True,'python':sys.version,'numpy':np.__version__,'scipy':scipy.__version__,'input_sha256':hashlib.sha256((R/'INPUT_SPEC.json').read_bytes()).hexdigest()}
(R/'PREFLIGHT.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
