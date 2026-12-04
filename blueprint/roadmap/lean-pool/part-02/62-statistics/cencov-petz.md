---
declaration: theorem
origin: cited
lean: LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher, LeanPool.CencovPetz.MonotoneMetricFamily.continuous_g_apply
statement: formalized
proof: formalized
---

# Finite Čencov-Petz Uniqueness

> Derives continuity of metric evaluations on finite open probability simplices from monotonicity under Markov morphisms. On finite alphabets in Type, a monotone metric family is a fixed scalar multiple of the Fisher information metric.

*Quoted from the card [LeanPool/projects/cencov-petz.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/cencov-petz.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/CencovFinite.html#LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher) (theorem; a main declaration), declared in [LeanPool/CencovPetz/CencovFinite.lean, line 75](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/CencovFinite.lean#L75): “Shows that a metric family monotone under all Markov morphisms is a scalar multiple of Fisher on every finite open simplex in Type. The same scalar is determined at the uniform two-point simplex.” Its source, as the card gives it: “N. N. Chentsov, Statistical Decision Rules and Optimal Inference, AMS Translations of Mathematical Monographs 53, 1982.”
- [`LeanPool.CencovPetz.MonotoneMetricFamily.continuous_g_apply`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/MonotoneMetricContinuity.html#LeanPool.CencovPetz.MonotoneMetricFamily.continuous_g_apply) (theorem; a main declaration), declared in [LeanPool/CencovPetz/MonotoneMetricContinuity.lean, line 152](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/MonotoneMetricContinuity.lean#L152): “Derives continuity in the simplex point for fixed tangent vectors from Markov monotonicity, for finite alphabets in any universe.”
- [`LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher_of_continuous`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/CencovFinite.html#LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher_of_continuous) (theorem), declared in [LeanPool/CencovPetz/CencovFinite.lean, line 47](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/CencovFinite.lean#L47): “Gives the scalar Fisher-form identity from continuity on an alphabet with two distinct elements.”
- [`LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher_of_isRational`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/CencovSplitPoint.html#LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher_of_isRational) (theorem), declared in [LeanPool/CencovPetz/CencovSplitPoint.lean, line 225](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/CencovSplitPoint.lean#L225): “Establishes the scalar Fisher-form identity at rational simplex points using split representations.”
- [`LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher_of_isSplitRepresentable`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/CencovSplitPoint.html#LeanPool.CencovPetz.MonotoneMetricFamily.eq_smul_fisher_of_isSplitRepresentable) (theorem), declared in [LeanPool/CencovPetz/CencovSplitPoint.lean, line 48](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/CencovSplitPoint.lean#L48): “Proves the scalar Fisher-form identity for simplex points represented as pushforwards of uniform distributions under splitting maps.”
- [`LeanPool.CencovPetz.MonotoneMetricFamily.uniformScalar_eq_uniformScalar_two`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/UniformScalarConstant.html#LeanPool.CencovPetz.MonotoneMetricFamily.uniformScalar_eq_uniformScalar_two) (theorem), declared in [LeanPool/CencovPetz/UniformScalarConstant.lean, line 220](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/UniformScalarConstant.lean#L220): “Shows that the uniform-point scalar is independent of simplex dimension once the dimension is at least two.”
- [`LeanPool.CencovPetz.TangentFin.Bilin.B_eq_smul_fisherBilin_uniform`](https://leanpool.github.io/lean-pool/LeanPool/CencovPetz/UniformScalarMultiple.html#LeanPool.CencovPetz.TangentFin.Bilin.B_eq_smul_fisherBilin_uniform) (lemma), declared in [LeanPool/CencovPetz/UniformScalarMultiple.lean, line 366](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz/UniformScalarMultiple.lean#L366): “Proves that the permutation-invariant bilinear form at a uniform finite simplex point is a scalar multiple of the Fisher bilinear form.”

## Project

- Authors: Adam Benenson.
- Source: *Statistical Decision Rules and Optimal Inference* by N. N. Chentsov, [https://bookstore.ams.org/mmono-53](https://bookstore.ams.org/mmono-53).
- Project repository: [abenenson/cencov-petz](https://github.com/abenenson/cencov-petz).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 62B10, 53C21.
- In Lean Pool: [LeanPool/CencovPetz](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz), from the card [LeanPool/projects/cencov-petz.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/cencov-petz.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/cencov-petz.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/cencov-petz.yaml)
- [Lean Pool at babbe95b: LeanPool/CencovPetz](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/CencovPetz)
