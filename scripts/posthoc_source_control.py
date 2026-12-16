from pathlib import Path
import json,math
import numpy as np
R=Path(__file__).resolve().parents[1];s=json.loads((R/'INPUT_SPEC.json').read_text());d=json.loads((R/'analysis/study.json').read_text());z=np.load(R/'analysis/sufficient-statistics.npz');phi=(s['sigma']*s['C']/s['B'])**2;beta=s['beta2'];rows=[]
for c in d['cases']:
 t=c['T'];decay=sum(beta**(2*k) for k in range(t));nu=2*math.sqrt(decay)*(phi+s['sigma']*s['C']**2/s['B']);b=4*phi;log=math.log(2/s['alpha']);root=math.sqrt(2*nu*nu*log);delta=root if root<=nu*nu/b else 2*b*log;radius=(1-beta)/(1-beta**t)*delta
 error=2*c['g']*z[f'L_{t}']+z[f'Q_{t}'];count=int(np.count_nonzero(abs(error)>radius));rows.append({'id':c['id'],'T':t,'radius':radius,'exceedances':count,'rate':count/s['trajectories'],'posthoc':True})
(R/'analysis/POSTHOC_SOURCE_CONTROL.json').write_text(json.dumps({'source':'arXivv1 main Proposition4; posthoc on unchanged saved arrays','rows':rows},indent=2)+'\n')
print('Added source Proposition4 control for',len(rows),'fixed cases; original outcomes unchanged')
