# Conventional sufficient bound used in this diagnostic

For fixed scalar gradients |g_k|≤C and independent Z_k~N(0,Φ), normalized nonnegative weightsw_k, defineG=2Σw_k*g_k*Z_k andQ=Σw_k*(Z_k²−Φ). Then the corrected moment error isG+Q.

G is centered Gaussian with variance4ΦΣw_k²*g_k²≤4C²ΦΣw_k². Withl=ln(4/α), a Gaussian tail bound givesP(|G|>sqrt(8C²ΦΣw_k²*l))≤α/2.

The ordinary weighted chi-square upper tail isP(Q>2sqrt(Φ²Σw_k²*l)+2Φmax(w_k)*l)≤exp(−l); the lower tail is bounded byexp(−l) at2sqrt(Φ²Σw_k²*l). Thus the two-sided, larger upper radius has probability at most2exp(−l)=α/2. A union bound and triangle inequality yield total tail probability at mostα for the sum of the two radii.

This is conventional concentration reasoning, not a new theorem. It requires fixed gradients and independent Gaussian noise; this document does not prove an adaptive-optimization guarantee. ReplacingCwith|g| is permissible for our known constant authored gradient but exposes clean information in real private settings, so that comparator is an oracle diagnostic only. Numerical coverage checks do not replace these assumptions or prove exact tightness.
