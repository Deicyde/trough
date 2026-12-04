---
declaration: theorem
origin: cited
lean: Critical2DKPZ.SHF.Moments.criticalPolymerMomentLimit, Critical2DKPZ.SHF.Moments.criticalPolymerMovingMomentLimit, Critical2DKPZ.SHF.Moments.criticalPolymerWordLimits
statement: formalized
proof: formalized
---

# Moment limits for the critical two-dimensional Gaussian polymer

> Proves convergence of the first four joint moments of compact endpoint pairings for the period-two planar Gaussian directed polymer, at fixed times and along converging time intervals. The limit is the delta-Bose moment integral with the critical parameter shifted by the Euler–Mascheroni constant. The proofs include limits of individual collision diagrams, geometric domination of their sums, and vanishing of the non-pair remainder. The model and test class are those used in the Gaussian moment step of the critical 2D stochastic heat flow construction.

*Quoted from the card [LeanPool/projects/critical-polymer-moments.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/critical-polymer-moments.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Critical2DKPZ.SHF.Moments.criticalPolymerMomentLimit`](https://leanpool.github.io/lean-pool/LeanPool/CriticalPolymerMoments.html#Critical2DKPZ.SHF.Moments.criticalPolymerMomentLimit) (theorem; a main declaration), declared in [LeanPool/CriticalPolymerMoments.lean, line 63](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CriticalPolymerMoments.lean#L63): “For any critical parameter and fixed nonnegative start and strictly later end times, the expectation of the product of one to four compactly supported continuous endpoint tests paired against the Gaussian polymer measure tends to the corresponding delta-Bose moment integral.”
- [`Critical2DKPZ.SHF.Moments.criticalPolymerMovingMomentLimit`](https://leanpool.github.io/lean-pool/LeanPool/CriticalPolymerMoments.html#Critical2DKPZ.SHF.Moments.criticalPolymerMovingMomentLimit) (theorem; a main declaration), declared in [LeanPool/CriticalPolymerMoments.lean, line 52](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CriticalPolymerMoments.lean#L52): “For converging time sequences with nonnegative starts and a strictly positive limiting duration, the rescaled Gaussian polymer densities give the same limit for one to four compactly supported endpoint pairings.”
- [`Critical2DKPZ.SHF.Moments.criticalPolymerWordLimits`](https://leanpool.github.io/lean-pool/LeanPool/CriticalPolymerMoments.html#Critical2DKPZ.SHF.Moments.criticalPolymerWordLimits) (theorem; a main declaration), declared in [LeanPool/CriticalPolymerMoments.lean, line 45](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CriticalPolymerMoments.lean#L45): “Every tested collision word for at most four replicas has the limiting diagram integral specified by the continuum kernels.”

## Project

- Authors: Scott Armstrong, Ahmed Bou-Rabee, Tuomo Kuusi.
- Source: *The Critical 2D KPZ Process*, [arXiv:2610.31614v1](https://arxiv.org/abs/2610.31614v1).
- Project repository: [scottnarmstrong/Critical2DKPZ](https://github.com/scottnarmstrong/Critical2DKPZ), at commit [f1c98dac](https://github.com/scottnarmstrong/Critical2DKPZ/tree/f1c98dacb2a83737096bd976019dfa2c5986ee5a).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60H17, 60F17, 82D60.
- In Lean Pool: [LeanPool/CriticalPolymerMoments](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CriticalPolymerMoments), from the card [LeanPool/projects/critical-polymer-moments.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/critical-polymer-moments.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/critical-polymer-moments.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/critical-polymer-moments.yaml)
- [Lean Pool at babbe95b: LeanPool/CriticalPolymerMoments](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CriticalPolymerMoments)
