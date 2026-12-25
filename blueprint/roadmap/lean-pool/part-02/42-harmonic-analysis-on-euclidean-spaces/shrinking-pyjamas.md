---
declaration: lemma
origin: cited
lean: Li2611.counterSeq_isPositiveDivergent, Li2611.counterSeq_antitone, Li2611.counterSeq_no_tuple_cover, Li2611.TrigRep.tendsto_planarAvg, Li2611.sum_abs_uTildeCoeff_le
statement: formalized
proof: formalized
---

# A divergent-series counterexample to the shrinking pyjama problem

> Gives a negative answer to Sida Li's Problem 5.1. A positive nonincreasing sequence of widths with divergent sum is constructed in blocks, and for any finite collection of unit complex directions the associated rotated periodic stripes fail to cover the complex plane. The proof develops uniform Fourier coefficient bounds for periodic trapezoids and their Fejér convolutions, computes the planar mean of finite cosine sums represented by real-coefficient complex exponential expansions, and controls the mean across blocks by eliminating repeated directions up to sign.

*Quoted from the card [LeanPool/projects/shrinking-pyjamas.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/shrinking-pyjamas.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 5 of their declarations in the project's files at commit [51313807](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`Li2611.counterSeq_isPositiveDivergent`](https://leanpool.github.io/lean-pool/LeanPool/ShrinkingPyjamas/Counterexample.html#Li2611.counterSeq_isPositiveDivergent) (lemma; a main declaration), declared in [LeanPool/ShrinkingPyjamas/Counterexample.lean, line 147](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas/Counterexample.lean#L147): “The explicitly constructed block sequence is positive and is not summable.” Its source, as the card gives it: “Properties of the width sequence, Section 1 of the pinned PROOF.md.”
- [`Li2611.counterSeq_antitone`](https://leanpool.github.io/lean-pool/LeanPool/ShrinkingPyjamas/Counterexample.html#Li2611.counterSeq_antitone) (lemma; a main declaration), declared in [LeanPool/ShrinkingPyjamas/Counterexample.lean, line 122](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas/Counterexample.lean#L122): “The width sequence is nonincreasing.” Its source, as the card gives it: “Properties of the width sequence, Section 1 of the pinned PROOF.md.”
- [`Li2611.counterSeq_no_tuple_cover`](https://leanpool.github.io/lean-pool/LeanPool/ShrinkingPyjamas/Counterexample.html#Li2611.counterSeq_no_tuple_cover) (theorem; a main declaration), declared in [LeanPool/ShrinkingPyjamas/Counterexample.lean, line 549](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas/Counterexample.lean#L549): “For every finite tuple of unit-norm complex numbers, the union of stripes with the corresponding initial widths of the sequence is a proper subset of the plane.” Its source, as the card gives it: “Theorem 1 in the pinned research note, answering Problem 5.1 of arXiv:2611.26622v1, page 41. The port exposes the upstream proof for arbitrary tuples.”
- [`Li2611.TrigRep.tendsto_planarAvg`](https://leanpool.github.io/lean-pool/LeanPool/ShrinkingPyjamas/PlanarMean.html#Li2611.TrigRep.tendsto_planarAvg) (lemma; a main declaration), declared in [LeanPool/ShrinkingPyjamas/PlanarMean.lean, line 266](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas/PlanarMean.lean#L266): “For a real-valued function with a finite complex exponential expansion having real coefficients, its averages over growing squares converge to the sum of its zero-frequency coefficients.” Its source, as the card gives it: “Section 3 of the pinned PROOF.md and PlanarMean.lean.”
- [`Li2611.sum_abs_uTildeCoeff_le`](https://leanpool.github.io/lean-pool/LeanPool/ShrinkingPyjamas/FejerTrapezoid.html#Li2611.sum_abs_uTildeCoeff_le) (lemma; a main declaration), declared in [LeanPool/ShrinkingPyjamas/FejerTrapezoid.lean, line 1054](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas/FejerTrapezoid.lean#L1054): “For a positive width δ ≤ 1/48, the Fourier coefficient l1 norm of one minus the Fejér-smoothed trapezoid is at most 9 at every truncation length.” Its source, as the card gives it: “Section 2 of the pinned PROOF.md and FejerTrapezoid.lean.”

## Project

- Authors: Linh V. H. Le.
- Source: *A Divergent-Series Counterexample to the Shrinking Pyjama Problem*, [https://github.com/linh-math-proofs/li-2611-26622-p51/blob/24d5d00bb12d210d6bd704a41f4228cb694cb0e3/NOTE.pdf](https://github.com/linh-math-proofs/li-2611-26622-p51/blob/24d5d00bb12d210d6bd704a41f4228cb694cb0e3/NOTE.pdf).
- Project repository: [linh-math-proofs/li-2611-26622-p51](https://github.com/linh-math-proofs/li-2611-26622-p51), at commit [24d5d00b](https://github.com/linh-math-proofs/li-2611-26622-p51/tree/24d5d00bb12d210d6bd704a41f4228cb694cb0e3).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 42A05, 52C15, 11J71.
- In Lean Pool: [LeanPool/ShrinkingPyjamas](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas), from the card [LeanPool/projects/shrinking-pyjamas.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/shrinking-pyjamas.yaml).

## Sources

- [Lean Pool at 51313807: LeanPool/projects/shrinking-pyjamas.yaml](https://github.com/LeanPool/lean-pool/blob/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/projects/shrinking-pyjamas.yaml)
- [Lean Pool at 51313807: LeanPool/ShrinkingPyjamas](https://github.com/LeanPool/lean-pool/tree/51313807534a39e058e6267ea2468b0e1b226f95/LeanPool/ShrinkingPyjamas)
