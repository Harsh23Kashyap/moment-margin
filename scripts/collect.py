"""Collect the registered fixed-gradient concentration diagnostic, CPU only."""
import argparse,hashlib,json,math,subprocess
from pathlib import Path
import numpy as np
from scipy.stats import ncx2
from scipy.optimize import brentq
from bounds import weights,source_radius,full_radius,single_step_tail,wilson
R=Path(__file__).resolve().parents[1]
def run(out):
 spec=json.loads((R/'INPUT_SPEC.json').read_text());n=spec['trajectories'];steps=spec['checkpoints'];beta=spec['beta2'];alpha=spec['alpha'];C=spec['C'];phi=(spec['sigma']*C/spec['B'])**2
 rng=np.random.Generator(np.random.PCG64(spec['seed']))
 w={t:weights(beta,t) for t in steps};linear={t:np.empty(n) for t in steps};quadratic={t:np.empty(n) for t in steps};raw=None
 for start in range(0,n,spec['chunk']):
  z=rng.standard_normal((spec['chunk'],max(steps)),dtype=np.float64)*math.sqrt(phi)
  if start==0:raw=z[:spec['first_raw_trajectories']].copy()
  for t in steps:
   segment=z[:,:t]
   linear[t][start:start+len(z)]=segment@w[t]
   quadratic[t][start:start+len(z)]=(segment*segment-phi)@w[t]
  print(f'Trajectories {start+len(z)}/{n}',flush=True)
 out.mkdir(parents=True,exist_ok=True)
 np.savez_compressed(out/'sufficient-statistics.npz',**{**{f'L_{t}':linear[t] for t in steps},**{f'Q_{t}':quadratic[t] for t in steps}})
 np.savez_compressed(out/'first128-noise.npz',noise=raw)
 cases=[]
 for t in steps:
  for fraction in spec['gradient_fractions']:
   g=C*fraction;L=linear[t];Q=quadratic[t];error=2*g*L+Q;var=(4*g*g*phi+2*phi*phi)*float(w[t]@w[t]);sd=math.sqrt(var)
   radii={'displayed':source_radius(beta,t,phi,alpha),'appendix_factor2':source_radius(beta,t,phi,alpha,2),'full_public_C':full_radius(w[t],phi,alpha,C),'oracle_known_g':full_radius(w[t],phi,alpha,g),'exact_single_step':None}
   exact_tail=None;exact_chi_tail=None
   if t==1:
    radius=radii['displayed'];exact_tail=single_step_tail(g,phi,radius)
    noncentral=g*g/phi
    def tail_scaled(a):return float(ncx2.sf(1+noncentral+a,1,noncentral)+(ncx2.cdf(1+noncentral-a,1,noncentral) if 1+noncentral>a else 0))
    exact_chi_tail=tail_scaled(radius/phi)
    high=1.0
    while tail_scaled(high)>alpha:high*=2
    radii['exact_single_step']=float(brentq(lambda x:tail_scaled(x)-alpha,0,high,xtol=1e-12,rtol=1e-14)*phi)
   measures={}
   for method,radius in radii.items():
    if radius is None:measures[method]=None;continue
    count=int(np.count_nonzero(np.abs(error)>radius));measures[method]={'radius':radius,'exceedances':count,'rate':count/n,'wilson95':wilson(count,n)}
   hist,edges=np.histogram(error,bins=spec['histogram_bins'],range=(-spec['histogram_sd_range']*sd,spec['histogram_sd_range']*sd))
   cases.append({'id':f'case-{len(cases)+1:02d}','T':t,'g':g,'gradient_fraction':fraction,'phi':phi,'beta':beta,'alpha':alpha,'weights_squared_sum':float(w[t]@w[t]),'analytic_variance':var,'sample_variance':float(error.var(ddof=1)),'variance_ratio':float(error.var(ddof=1)/var),'sample_mean':float(error.mean()),'linear_variance':float((2*g*L).var(ddof=1)),'quadratic_variance':float(Q.var(ddof=1)),'sample_linear_quadratic_covariance':float(np.cov(2*g*L,Q,ddof=1)[0,1]),'methods':measures,'exact_displayed_tail_normal':exact_tail,'exact_displayed_tail_ncx2':exact_chi_tail,'histogram':{'counts':hist.tolist(),'edges':edges.tolist(),'underflow':int(np.count_nonzero(error<edges[0])),'overflow':int(np.count_nonzero(error>edges[-1]))},'first32':{'linear':(2*g*L[:32]).tolist(),'quadratic':Q[:32].tolist(),'error':error[:32].tolist()}})
 primary1=next(c for c in cases if c['T']==1 and c['gradient_fraction']==.1)
 primary2=next(c for c in cases if c['T']==10000 and c['gradient_fraction']==.1)
 summary={'scenarios':len(cases),'trajectories_per_scenario':n,'unique_noise_trajectories':n,'noise_steps_per_trajectory':max(steps),'total_unique_gaussian_draws':n*max(steps),'primary1':{'case':primary1['id'],'actual_tail_probability':primary1['exact_displayed_tail_normal'],'independent_ncx2_tail_probability':primary1['exact_displayed_tail_ncx2'],'nominal_tail':alpha,'counterexample_under_stated_definitions':primary1['exact_displayed_tail_normal']>alpha+1e-8},'primary2':{'case':primary2['id'],**primary2['methods']['displayed'],'wilson_lower_exceeds_nominal':primary2['methods']['displayed']['wilson95'][0]>alpha},'source_displayed_undercoverage_cases_by_unadjusted_wilson_lower':sum(c['methods']['displayed']['wilson95'][0]>alpha for c in cases),'full_public_C_exceedances_by_case':[c['methods']['full_public_C']['exceedances'] for c in cases],'scope':'Fixed authored gradient trajectories and independent Gaussian noise; arXivv1 concentration audit, not trained-model reproduction or privacy failure.'}
 study={'schema':1,'input_spec':spec,'summary':summary,'cases':cases};(out/'study.json').write_text(json.dumps(study,separators=(',',':'),allow_nan=False)+'\n')
 (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 (out/'TERMINAL.json').write_text(json.dumps({'complete':True,'trajectories':n,'cases':len(cases),'files':{name:hashlib.sha256((out/name).read_bytes()).hexdigest() for name in ['sufficient-statistics.npz','first128-noise.npz','study.json','summary.json']}},indent=2)+'\n')
 print('COLLECTION TERMINAL',len(cases),n,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=R/'analysis');a=p.parse_args();run(a.out)
