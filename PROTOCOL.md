# Moment Margin — prospective fixed-gradient coverage audit

Freeze before any numerical audit outputs or random draws. Scope is arXiv2312.14334v1, not an inaccessible final proceedings PDF (AAAI primary download403). The author-linked optimizer source was read privately; no license identified, so own implementation only. Prior variable-noise brainstorm is not the registered study.

## Question and source fidelity
The paper's fixed-trajectory Proposition3 bounds |vhat_corrected−vhat_clean|. With fixed scalar clipped gradients g_k and independent Gaussian noise Z_k~N(0,Φ), exact expansion is:
E = Σ_k w_k [2*g_k*Z_k + Z_k²−Φ], w_k=(1−β)*β^(T−k)/(1−β^T).
The paper's displayed bound uses ν=4Φ sqrt(Σ β^(2k)), b=4Φ (main statement and Table3). Its appendix proof concentrates squared noise and has an intermediate factor2 rather than4. Audit the larger displayed4Φ convention as primary, retain appendix2Φ only as a labelled secondary, not a convenient substitution. This question concerns a finite-sample bound, not bias-correction expectation, optimizer performance, or differential-privacy validity.

## Fixed parameters and primary tests
C=0.1, σ=0.4, B=256, Φ=(σ*C/B)^2, β=0.999, α=0.05; source SNLI numerical configuration. Fixed scalar gradients g/C∈{0,0.0001,0.001,0.01,0.1,1}. All obey clipping bound. No minibatch randomness or parameter adaptation; this is the fixed-in-advance setting. Not a trained model or a reproduction of SNLI accuracy.

Primary1: T=1,g=0.01. Compute actual tail probability of |(g+Z)^2−g²−Φ|>ξ_displayed using standard-normal interval probabilities. A second implementation uses a noncentral-chi-square distribution. Require absolute agreement1e-10. Criterion indicating a counterexample to a universal95% bound under these definitions: actual tail probability>0.05+1e-8. This is a deterministic probability computation, not a finite-world empirical proof.

Primary2: T=10000,g=0.01,8192 independent Gaussian trajectories, seed2026121701, numpyPCG64. Compute the count exceeding displayedξ and a95% Wilson interval. Report all count/interval values. Evidence of undercoverage if lower Wilson endpoint>0.05. This is a prespecified individual diagnostic, not a population of datasets or training algorithms.

## Additional fixed diagnostic census
T∈{1,10,100,1000,10000}, six gradient fractions above =30scenarios, same8192 trajectory prefixes per T/gradient to make changes inspectable. Dependence across cases is explicit; do not treat30cases as independent replications. Generate8192×10000 standard-normal values in128-trajectory chunks, one fixed row-major PCG64stream. Retain sufficient statistics L_T=Σ wZ and Q_T=Σ w(Z²−Φ); errors2gL+Q, exactcleanmomentg². All numeric outcomes remain uninspected until collector terminal. Save allL/Q arrays and percasecounts/variance/quantiles. Histograms fixed101bins over ±8analyticstandarddeviations, under/overflow counts retained; first32paired trajectory values saved percase for browser inspection, no cherry-picking.

## Comparators
Displayed source bound: s=(1−β)/(1−β^T), S=Σβ^(2k), ν=4Φ√S,b=4Φ,L=ln(2/α). Invert the source's two-regime bound: δ=√(2ν²L) if that is≤ν²/b, otherwise δ=2bL; ξ=sδ. Confirm sourceTable3 T10000 entry5.933e−9 within0.1% relative tolerance before collection. Keep that source-projection check distinct from coverage.

Conventional full-error sufficient bound: Gaussian linear term plus Laurent–Massart squared-noise term and a union bound. Let a_k=w_kΦ, l=ln(4/α), q²=4C²Φ Σw_k². Radius =sqrt(2q²*l)+2sqrt(Σa_k²*l)+2max(a_k)*l. It uses public clipping C, not the private gradient g. Under independent Gaussian noise and fixed gradient coordinates bounded by C, this controls the complete error at α (conservative). Also show a diagnostic oracle version replacingCwith|g|; oracle is not a privacy-safe calibration method because g is clean information. Exact single-step noncentral chi-square quantiles serve as an ordinary stronger distributional control, not a novel method.

Report exceedance rates/intervals and radius ratios for all methods. No claim that the sufficient bound is tight or improves model accuracy. No adaptive trajectory or privacy-accounting conclusions; a fixed-trajectory counterexample does not refute the DP post-processing argument. No currently published final-paper bug claim without final-version access.

## Validation and failure policy
Independent checker: own scalar recurrence for the first32trajectories at each checkpoint, exact algebra/variance identity, source bound via a separately coded formula, normal-CDF probability vs scipy.stats.ncx2, complete summary/histogram/count reconstruction from savedL/Q, all30cases and8192traces. First128trajectories'rawZ retained for independent recurrence; generatorchunksize128. Analytic Var(E)=(4g²Φ+2Φ²)Σw², Cov(linear,quadratic)=0 under Gaussian symmetry; estimate samplevariance and report ratios, do not filter on agreement. Allfloat comparisons1e-10relative plus1e-18absolute, except independentCDFabsolute1e-10. Fresh collector rerun with pinnedversions must reproduce data arrays and summaries exactly. CI may use same pinnedPython/numpy/scipy; platform differences retained, not coerced.

Freeze protocol, scripts, dependency versions and input specification in Git before collection. Preflight uses only formula/source constants and deterministic algebra fixtures (no random coverage outcomes). set-e for execution chains. Retain first failures and any amended protocol separately. No tuning after seeing tails.

## Application and publication
A useful bound-inspection desk: show displayed source bound beside full-error conventional control; reveal linear/quadratic decomposition, fixed-gradient assumption, failure probability, saved trajectory residual, and explicit source-version caveat. Allow source-bound case selection and an assumption review export. Do not accept real private gradients or imply uploading them preserves privacy. Question/result/example before disclosures. OwncodeMIT; no unlicensed authorcode/PDF/privatecontactcache. No emails, forms or messages sent.
