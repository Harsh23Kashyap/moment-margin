# Moment Margin

A fixed-gradient concentration diagnostic related to DP-AdamBC, with an interactive margin review.

The registered 10,000-step example has 7,653 of 8,192 Gaussian trajectories outside the displayed arXiv v1 Proposition 3 radius (93.42%, nominal tail 5%). A separate exact single-step calculation gives 81.77% exceedance. These are authored scalar-gradient experiments, not trained-model accuracy or privacy failures. The paper also has a gradient-dependent Proposition 4; that comparison is included and labelled posthoc. No claim about an error in the final published version is established here.

[Interactive review](https://harsh23kashyap.github.io/moment-margin/) · [Protocol](PROTOCOL.md) · [Findings and limits](FINDINGS.md) · [Full-error control](FULL_ERROR_BOUND.md)

## Reproduce

Use Python3.14.7. Install the pinned packages in a virtual environment:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/check_seals.py
.venv/bin/python scripts/check.py
.venv/bin/python scripts/audit_extended.py
.venv/bin/python scripts/collect.py --out analysis/fresh
.venv/bin/python scripts/check.py analysis/fresh
.venv/bin/python scripts/check_exact_repeat.py analysis/fresh
.venv/bin/python scripts/build_site.py
python3 -m http.server --directory _site 8000
```

The collector generates 81,920,000 unique Gaussian draws on a CPU. The 30 scenarios share the same 8,192 trajectories; they are not 30 independent datasets. Original outputs remain sealed. The local fresh repeat was byte-identical; cross-platform repeat status is recorded separately by CI rather than assumed. Scientific check tolerances are fixed in the registered checker; strict byte-repeat failures are retained.

## Source and provenance

Tang, Shpilevskiy and Lécuyer, *DP-AdamBC: Your DP-Adam Is Actually DP-SGD (Unless You Apply Bias Correction)*, AAAI2024, DOI10.1609/aaai.v38i14.29451. [Read arXiv2312.14334v1](https://arxiv.org/pdf/2312.14334v1). The version1 PDF was read in full, including appendices, figures and tables. The final publisher download returned403, so final-version equivalence is not claimed. Author implementation c488ddf7c7d2d2326b19341d31fe3c69c903cfdf was inspected, not executed or redistributed; no license was found. The repository contains independently written diagnostic code and generated Gaussian data, not copied author code or the paper PDF.

The browser application compares all30 cases, shows actual saved histograms, separates linear and squared-noise terms, and exports a source-bound review. Known-gradient oracle controls use clean information and are diagnostic only. Read UI_QA.md for coverage and unverified manual accessibility/performance checks.

## First cloud repeat

The first Linux run49854143513 completed collection and passed the independent checker, but failed strict byte comparison against the original Mac outputs. All four output files differed. The original failure and downloaded artifact are retained, and the scientific files were not replaced. See analysis/CLOUD_REPEAT_REVIEW.json for observed comparisons. The publication workflow now verifies the sealed saved evidence and projection; a green publication run is not a fresh byte-identical cloud reproduction. The strict repeat workflow remains separately available without relaxed criteria.
