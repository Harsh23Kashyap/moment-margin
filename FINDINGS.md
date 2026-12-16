# Moment Margin findings

## What was actually tested

A fixed scalar clipped-gradient moment estimator with independent Gaussian noise, using the displayed Proposition3 parameters in arXiv2312.14334v1. No model training, data-set accuracy reproduction, membership audit or privacy-accounting failure test was performed. The final AAAI primary download returned403. Results are source-version specific; do not present this as a confirmed current-paper erratum.

Protocol c3411f8 and implementation7cb5c6d preceded first numeric outcomes9962cc3. Thirty prespecified parameter combinations;8192 independent noise trajectories,10000steps each, shared prefixes across combinations (81,920,000 unique Gaussian draws). All outputs retained; no tuning/rerun selection. Independent recurrence/distribution/count/histogram checker passed; fresh complete run reproduced study, summary and both compressed arrays byte for byte.

## Primary results

Single-step prespecified gradient g=.01, clipping C=.1,noise multiplierσ=.4,B256: actual probability of exceeding the displayed radius is0.817686157985082. Independent noncentral-chi-square probability0.8176861579850794. Both greatly exceed nominal0.05 under the stated definitions. This is a deterministic distribution calculation on a deliberately constructed valid fixed-gradient case, not an estimate of failures in trained networks.

At T10000 with the same fixed gradient,7653/8192 trajectories exceed the displayed radius5.933015656920953e−9:93.4204%,95%Wilson[92.8629%,93.9372%]. This is the prespecified second diagnostic, not an independent dataset replication. Fourteen of30displayed-bound cases have an unadjusted Wilson lower endpoint above5%; this count is descriptive, not a multiple-testing-adjusted census claim.

## Why the distinction matters

The full error equals2*g*ΣwZ + Σw(Z²−Φ). Subtracting expected noise variance makes the moment estimate unbiased under fixed gradients, but the linear gradient–noise term remains. The arXiv Proposition3 proof concentrates squared noise. The separate main Proposition4 already includes a gradient-related term. Its fixed-gradient special-case control was added POSTHOC after first outcomes and is labelled as such. No suggestion that the paper omits every relevant bound or that the optimizer/private post-processing is invalid.

The registered ordinary full-error control uses Gaussian concentration, Laurent–Massart and a union bound with public clipping C; it can be conservative. Oracle-known-g uses clean information and is diagnostic only, not privacy-safe public calibration. The paper's source Proposition4 and the conventional full-error control do not show the same severe undercoverage on these fixed cases. No optimizer accuracy improvement or new concentration theorem claimed.

## Use and limits

The application reviews an uncertainty margin: select a fixed case, compare source and conventional radii, inspect a saved trajectory's linear and squared-noise components, and export assumptions/results. It accepts no private gradients. All30cases and histogram overflow counts remain available. Empirical trajectory probabilities do not validate adaptive optimization, clinical/security deployment, or the general source Proposition4 martingale proof. An independent theoretical review and final-version comparison remain useful before any outreach claim.
