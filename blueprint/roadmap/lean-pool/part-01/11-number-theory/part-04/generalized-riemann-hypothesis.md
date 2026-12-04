---
declaration: theorem
origin: cited
lean: GRH.riemannHypothesis, GRH.riemannZeta_eq_zero_re, GRH.LFunction_ne_zero_of_half_lt_re, GRH.LFunction_eq_zero_re, GRH.LFunction_eq_zero_re_of_isPrimitive
statement: formalized
proof: formalized
---

# The Riemann hypothesis and GRH for Dirichlet L-functions

> The compact edition of the Alpöge–Claude proof gives an unconditional proof of the Riemann hypothesis in Mathlib's formulation and establishes that every zero of every Dirichlet L-function in the open critical strip lies on the critical line. The argument proves nonvanishing to the right of the critical line and applies the functional equation. The nonvanishing theorem covers all positive moduli and both primitive and imprimitive characters, with the pole of the principal character at one excepted.

*Quoted from the card [LeanPool/projects/generalized-riemann-hypothesis.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/generalized-riemann-hypothesis.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [babbe95b](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`GRH.riemannHypothesis`](https://leanpool.github.io/lean-pool/LeanPool/GeneralizedRiemannHypothesis/Main.html#GRH.riemannHypothesis) (theorem; a main declaration), declared in [LeanPool/GeneralizedRiemannHypothesis/Main.lean, line 19](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis/Main.lean#L19): “Mathlib's proposition expressing the Riemann hypothesis holds.”
- [`GRH.riemannZeta_eq_zero_re`](https://leanpool.github.io/lean-pool/LeanPool/GeneralizedRiemannHypothesis/Main.html#GRH.riemannZeta_eq_zero_re) (theorem; a main declaration), declared in [LeanPool/GeneralizedRiemannHypothesis/Main.lean, line 22](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis/Main.lean#L22): “Every zero of the Riemann zeta function besides the negative even integers and the point one has real part one half.”
- [`GRH.LFunction_ne_zero_of_half_lt_re`](https://leanpool.github.io/lean-pool/LeanPool/GeneralizedRiemannHypothesis/Main.html#GRH.LFunction_ne_zero_of_half_lt_re) (theorem; a main declaration), declared in [LeanPool/GeneralizedRiemannHypothesis/Main.lean, line 25](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis/Main.lean#L25): “Every Dirichlet L-function is nonzero in the open half-plane to the right of the critical line, except for the pole of a principal character.”
- [`GRH.LFunction_eq_zero_re`](https://leanpool.github.io/lean-pool/LeanPool/GeneralizedRiemannHypothesis/Main.html#GRH.LFunction_eq_zero_re) (theorem; a main declaration), declared in [LeanPool/GeneralizedRiemannHypothesis/Main.lean, line 28](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis/Main.lean#L28): “For every Dirichlet character of positive modulus, every zero of its L-function in the open critical strip has real part one half.”
- [`GRH.LFunction_eq_zero_re_of_isPrimitive`](https://leanpool.github.io/lean-pool/LeanPool/GeneralizedRiemannHypothesis/Main.html#GRH.LFunction_eq_zero_re_of_isPrimitive) (theorem; a main declaration), declared in [LeanPool/GeneralizedRiemannHypothesis/Main.lean, line 31](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis/Main.lean#L31): “The critical-line statement holds for the L-function of every primitive Dirichlet character.”

## Project

- Authors: Levent Alpöge, Luke Sernau, Anthropic contributors.
- Source: [https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact).
- Project repository: [lsernau/grh-lean](https://github.com/lsernau/grh-lean), at commit [72fead10](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 11M26, 11M20, 11F27.
- In Lean Pool: [LeanPool/GeneralizedRiemannHypothesis](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis), from the card [LeanPool/projects/generalized-riemann-hypothesis.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/generalized-riemann-hypothesis.yaml).

## Sources

- [Lean Pool at babbe95b: LeanPool/projects/generalized-riemann-hypothesis.yaml](https://github.com/LeanPool/lean-pool/blob/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/projects/generalized-riemann-hypothesis.yaml)
- [Lean Pool at babbe95b: LeanPool/GeneralizedRiemannHypothesis](https://github.com/LeanPool/lean-pool/tree/babbe95b04ae2cbf4d160ff0345690cd64832e20/LeanPool/GeneralizedRiemannHypothesis)
