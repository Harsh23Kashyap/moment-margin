"""Additional frozen-output audit, preserving the original independent checker."""
from pathlib import Path
import json,math,hashlib
import numpy as np
R=Path(__file__).resolve().parents[1];O=R/'analysis';d=json.loads((O/'study.json').read_text());s=json.loads((R/'INPUT_SPEC.json').read_text());z=np.load(O/'sufficient-statistics.npz');p4=json.loads((O/'POSTHOC_SOURCE_CONTROL.json').read_text());alpha=s['alpha'];phi=(s['sigma']*s['C']/s['B'])**2;beta=s['beta2']
for c,row in zip(d['cases'],p4['rows']):
 t=c['T'];g=c['g'];L=z[f'L_{t}'];Q=z[f'Q_{t}'];E=2*g*L+Q;linear=2*g*L
 assert c['alpha']==alpha and c['phi']==phi and c['beta']==beta
 assert math.isclose(c['linear_variance'],float(linear.var(ddof=1)),rel_tol=1e-10,abs_tol=1e-18)
 assert math.isclose(c['quadratic_variance'],float(Q.var(ddof=1)),rel_tol=1e-10,abs_tol=1e-18)
 assert math.isclose(c['variance_ratio'],float(E.var(ddof=1)/c['analytic_variance']),rel_tol=1e-10,abs_tol=1e-18)
 assert math.isclose(c['sample_linear_quadratic_covariance'],float(np.cov(linear,Q,ddof=1)[0,1]),rel_tol=1e-10,abs_tol=1e-18)
 assert c['histogram']['underflow']==int((E<c['histogram']['edges'][0]).sum())
 assert c['histogram']['overflow']==int((E>c['histogram']['edges'][-1]).sum())
 ss=(1-beta**(2*t))/(1-beta*beta);nu=2*math.sqrt(ss)*(phi+s['C']*math.sqrt(phi));b=4*phi;l=math.log(2/alpha);root=nu*math.sqrt(2*l);radius=(1-beta)/(1-beta**t)*(root if root<=nu*nu/b else 2*b*l)
 assert row['id']==c['id'] and row['posthoc'] is True
 assert math.isclose(row['radius'],radius,rel_tol=1e-10,abs_tol=1e-18)
 assert row['exceedances']==int((abs(E)>radius).sum()) and row['rate']==row['exceedances']/s['trajectories']
summary=d['summary'];c1=d['cases'][4];c2=d['cases'][28]
assert summary['primary1']['counterexample_under_stated_definitions']==(c1['exact_displayed_tail_normal']>alpha+1e-8)
assert summary['primary1']['nominal_tail']==alpha
assert summary['primary1']['independent_ncx2_tail_probability']==c1['exact_displayed_tail_ncx2']
for key in ('radius','exceedances','rate','wilson95'):assert summary['primary2'][key]==c2['methods']['displayed'][key]
assert summary['primary2']['wilson_lower_exceeds_nominal']==(c2['methods']['displayed']['wilson95'][0]>alpha)
assert summary['source_displayed_undercoverage_cases_by_unadjusted_wilson_lower']==sum(c['methods']['displayed']['wilson95'][0]>alpha for c in d['cases'])
assert summary['full_public_C_exceedances_by_case']==[c['methods']['full_public_C']['exceedances'] for c in d['cases']]
assert summary['scenarios']==30 and summary['trajectories_per_scenario']==8192 and summary['total_unique_gaussian_draws']==81920000
for name,sha in json.loads((R/'SCIENTIFIC_SEALS.json').read_text()).items():assert hashlib.sha256((R/name).read_bytes()).hexdigest()==sha,name
site=json.loads((R/'site/study.json').read_text());post=site.pop('posthoc_source_control');assert site==d and post==p4
print(json.dumps({'pass':True,'all_source_control_metrics_checked':True,'all_summary_and_extra_statistics_checked':True,'original_science_seals_unchanged':True,'complete_site_projection_matches_sources':True},indent=2))
