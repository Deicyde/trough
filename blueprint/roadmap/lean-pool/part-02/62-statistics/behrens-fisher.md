---
declaration: theorem
origin: cited
lean: BehrensFisher.plugin_inequality_measurable, BehrensFisher.behrensFisher_interval_samples, BehrensFisher.behrensFisher_lowerBound_samples
statement: formalized
proof: formalized
---

# Conservative Behrens–Fisher fiducial intervals

> Taraldsen's plug-in inequality gives conservative coverage for linear combinations of means of independent normal samples with unknown variances. The development proves Student's theorem, constructs the required product Student laws and proves measurability of the quantile and coverage events.

*Quoted from the card [LeanPool/projects/behrens-fisher.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/behrens-fisher.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`BehrensFisher.plugin_inequality_measurable`](https://leanpool.github.io/lean-pool/LeanPool/BehrensFisher/Measurability.html#BehrensFisher.plugin_inequality_measurable) (theorem; a main declaration), declared in [LeanPool/BehrensFisher/Measurability.lean, line 153](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/BehrensFisher/Measurability.lean#L153): “For a vector of real location errors and an independent random scale vector whose coordinates are strictly positive almost surely, assume peakedness for a measurable nonnegative positively homogeneous loss. If a measurable threshold gives coverage at least max(0, 1 − ε) at every deterministic positive scale vector, the event using the observed scale vector is measurable and has probability at least the same bound. The parameter ε is any real number.” Its source, as the card gives it: “Taraldsen (2026), arXiv:2611.06987v2, Theorem 1. The pinned Lean formulation specializes the errors to real values and extends the allowed level parameter from 0 < ε < 1 to arbitrary real ε.”
- [`BehrensFisher.behrensFisher_interval_samples`](https://leanpool.github.io/lean-pool/LeanPool/BehrensFisher/Main.html#BehrensFisher.behrensFisher_interval_samples) (theorem; a main declaration), declared in [LeanPool/BehrensFisher/Main.lean, line 272](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/BehrensFisher/Main.lean#L272): “For finitely many independent normal samples with at least two observations and positive variance per group, the two-sided fiducial interval for any linear combination of population means has measurable coverage event and coverage probability at least max(0, 1 − ε) for every ε > 0.” Its source, as the card gives it: “Taraldsen (2026), arXiv:2611.06987v2, normal-sample application of Theorem 1 and Proposition 1 for 0 < ε < 1. The Lean declaration extends coverage to ε ≥ 1 with a zero lower bound.”
- [`BehrensFisher.behrensFisher_lowerBound_samples`](https://leanpool.github.io/lean-pool/LeanPool/BehrensFisher/Main.html#BehrensFisher.behrensFisher_lowerBound_samples) (theorem; a main declaration), declared in [LeanPool/BehrensFisher/Main.lean, line 304](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/BehrensFisher/Main.lean#L304): “In the same sample model the one-sided lower fiducial bound has coverage at least 1 − ε for 0 < ε ≤ 1/2. The Lean statement uses a quantile truncated at zero for all positive ε and proves measurability as well.” Its source, as the card gives it: “Kao's Lean release v1.1.0, one-sided lower bound. It applies Taraldsen (2026), arXiv:2611.06987v2, Theorem 1 and its remark on asymmetric losses, with N(x) = max(x, 0).”

## Project

- Authors: Ming-Chih Kao.
- Source: *Validity of the Behrens–Fisher solution*, [arXiv:2611.06987v2](https://arxiv.org/abs/2611.06987v2).
- Project repository: [koolkao/behrens-fisher-lean](https://github.com/koolkao/behrens-fisher-lean), at commit [1cc65889](https://github.com/koolkao/behrens-fisher-lean/tree/1cc65889907703b391fe052ab126e3da07f2360c).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 62F25, 62E15, 60E05.
- In Lean Pool: [LeanPool/BehrensFisher](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/BehrensFisher), from the card [LeanPool/projects/behrens-fisher.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/behrens-fisher.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/behrens-fisher.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/behrens-fisher.yaml)
- [Lean Pool at babbe95b: LeanPool/BehrensFisher](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/BehrensFisher)
