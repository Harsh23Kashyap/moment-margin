"""Independent recurrence and noncentral-chi-square audit; no collector imports."""
from pathlib import Path
import json,math,sys
import numpy as np
from scipy.stats import ncx2
R=Path(__file__).resolve().parents[1];O=Path(sys.argv[1]) if len(sys.argv)>1 else R/'analysis'
d=json.loads((O/'study.json').read_text());s=json.loads((R/'INPUT_SPEC.json').read_text());assert d['input_spec']==s
raw=np.load(O/'first128-noise.npz')['noise'];zdata=np.load(O/'sufficient-statistics.npz');n=s['trajectories'];phi=(s['C']*s['sigma']/s['B'])**2;beta=s['beta2'];alpha=s['alpha'];tol=lambda a,b:np.allclose(a,b,rtol=1e-10,atol=1e-18)
assert raw.shape==(128,10000);assert len(d['cases'])==30
# Scalar time recurrence applied independently to each of32 retained trajectories.
expected={}
for row in range(32):
 m=0.;v=0.
 for k,value in enumerate(raw[row],1):
  m=beta*m+(1-beta)*float(value);v=beta*v+(1-beta)*(float(value)**2-phi)
  if k in s['checkpoints']:expected.setdefault(k,[]).append((m/(1-beta**k),v/(1-beta**k)))
for t,rows in expected.items():assert tol(zdata[f'L_{t}'][:32],[a for a,b in rows]) and tol(zdata[f'Q_{t}'][:32],[b for a,b in rows])
def bounds(t,g):
 unnormalized=[beta**j for j in range(t)];total=sum(unnormalized);ww=np.array(unnormalized)/total;ss=float(sum(x*x for x in ww));scale=1/total
 nu=4*phi*math.sqrt(sum(x*x for x in unnormalized));b=4*phi;log=math.log(2/alpha);root=nu*math.sqrt(2*log);display=scale*(root if root<=nu*nu/b else 2*b*log)
 def expanded(limit):return 2*limit*math.sqrt(2*phi*ss*math.log(4/alpha))+2*phi*math.sqrt(ss*math.log(4/alpha))+2*float(max(ww))*phi*math.log(4/alpha)
 nu2=nu/2;root2=nu2*math.sqrt(2*log);appendix=scale*(root2 if root2<=nu2*nu2/b else 2*b*log)
 return ss,dict(displayed=display,appendix_factor2=appendix,full_public_C=expanded(s['C']),oracle_known_g=expanded(abs(g)))
def interval(k,n):
 p=k/n;z=1.959963984540054;den=1+z*z/n;ctr=(p+z*z/2/n)/den;rad=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/den;return[ctr-rad,ctr+rad]
for i,c in enumerate(d['cases']):
 t=s['checkpoints'][i//6];fraction=s['gradient_fractions'][i%6];g=fraction*s['C'];assert c['id']==f'case-{i+1:02d}' and c['T']==t and c['g']==g and c['gradient_fraction']==fraction
 L=zdata[f'L_{t}'];Q=zdata[f'Q_{t}'];assert len(L)==len(Q)==n;E=2*g*L+Q
 ss,radii=bounds(t,g);assert tol(c['weights_squared_sum'],ss);assert tol(c['analytic_variance'],(4*g*g*phi+2*phi*phi)*ss)
 for method,radius in radii.items():
  saved=c['methods'][method];assert tol(saved['radius'],radius),(c['id'],method)
  k=int((np.abs(E)>radius).sum());assert k==saved['exceedances'];assert saved['rate']==k/n;assert tol(saved['wilson95'],interval(k,n))
 assert tol(c['sample_variance'],float(np.var(E,ddof=1)));assert tol(c['sample_mean'],float(np.mean(E)))
 assert tol(c['first32']['linear'],2*g*L[:32]);assert tol(c['first32']['quadratic'],Q[:32]);assert tol(c['first32']['error'],E[:32])
 h=c['histogram'];counts,edges=np.histogram(E,bins=101,range=(-8*math.sqrt(c['analytic_variance']),8*math.sqrt(c['analytic_variance'])));assert counts.tolist()==h['counts'];assert tol(edges,h['edges']);assert sum(h['counts'])+h['underflow']+h['overflow']==n
 if t==1:
  nc=g*g/phi;radius=c['methods']['displayed']['radius'];upper=(g*g+phi+radius)/phi;lower=(g*g+phi-radius)/phi
  actual=float(ncx2.sf(upper,1,nc)+(ncx2.cdf(lower,1,nc) if lower>0 else 0))
  assert abs(actual-c['exact_displayed_tail_normal'])<=1e-10;assert abs(actual-c['exact_displayed_tail_ncx2'])<=1e-10
  exact=c['methods']['exact_single_step'];r=exact['radius']/phi;prob=float(ncx2.sf(1+nc+r,1,nc)+(ncx2.cdf(1+nc-r,1,nc) if 1+nc>r else 0));assert abs(prob-alpha)<1e-10
 else:assert c['methods']['exact_single_step'] is None
p1=d['cases'][4];p2=d['cases'][28];assert p1['id']==d['summary']['primary1']['case'];assert p2['id']==d['summary']['primary2']['case'];assert d['summary']['primary1']['actual_tail_probability']==p1['exact_displayed_tail_normal'];assert d['summary']['primary2']['exceedances']==p2['methods']['displayed']['exceedances']
report={'passed':True,'cases':30,'traces_per_case':n,'scalar_recurrences':32*10000,'all_saved_LQ_counts_and_histograms_reconstructed':True,'normal_vs_ncx2_checked':True,'tolerance_relative':1e-10,'tolerance_absolute':1e-18,'CDF_absolute_tolerance':1e-10}
print(json.dumps(report,indent=2))
