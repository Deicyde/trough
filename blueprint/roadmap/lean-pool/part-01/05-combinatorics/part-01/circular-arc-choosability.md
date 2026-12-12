---
declaration: theorem
origin: cited
lean: CircularArcChoosability.isKChoosable_of_colorable, CircularArcChoosability.tao_theorem_1_1
statement: formalized
proof: formalized
---

# Circular-arc graphs are chromatic-choosable

> Proves Tao's theorem that every finite circular-arc graph has list chromatic number equal to its chromatic number, which settles the Prowse–Woodall conjecture and MathOverflow question 456166. A k-colourable circular-arc graph is k-choosable. The proof follows Tao's argument via a coefficient formula for multivariate polynomials (an equal-size case of Schauz's formula), a graph polynomial built from extended arcs, and Mathlib's combinatorial Nullstellensatz. Extended arcs are encoded as strict minimisers of the forward distance within a colour class. The headline statement is also restated with arcs of AddCircle 1, Mathlib's chromatic number and a list chromatic number defined from scratch.

*Quoted from the card [LeanPool/projects/circular-arc-choosability.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/circular-arc-choosability.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 2 main results, each with its informal statement quoted from the card. The scan finds 2 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`CircularArcChoosability.isKChoosable_of_colorable`](https://leanpool.github.io/lean-pool/LeanPool/CircularArcChoosability/Main.html#CircularArcChoosability.isKChoosable_of_colorable) (theorem; a main declaration), declared in [LeanPool/CircularArcChoosability/Main.lean, line 109](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CircularArcChoosability/Main.lean#L109): “For every finite vertex type, if a simple graph is the intersection graph of a family of nonempty closed arcs of the circle and is k-colourable, then every assignment of k-element lists of natural numbers to the vertices admits a proper colouring choosing each colour from its list.” Its source, as the card gives it: “Tao (2026), arXiv:2611.20947v1, Theorem 1.1.”
- [`CircularArcChoosability.tao_theorem_1_1`](https://leanpool.github.io/lean-pool/LeanPool/CircularArcChoosability/ChromaticNumber.html#CircularArcChoosability.tao_theorem_1_1) (theorem; a main declaration), declared in [LeanPool/CircularArcChoosability/ChromaticNumber.lean, line 77](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CircularArcChoosability/ChromaticNumber.lean#L77): “For every finite circular-arc graph, given as the intersection graph of a set of nonempty closed arcs of the circle AddCircle 1, the chromatic number equals the list chromatic number.” Its source, as the card gives it: “Tao (2026), arXiv:2611.20947v1, Theorem 1.1, stated as chi(G) = chi_L(G).”

## Project

- Authors: Ming-Chih Kao.
- Source: *List colouring of circular-arc graphs* by R. Tao, [arXiv:2611.20947](https://arxiv.org/abs/2611.20947).
- Project repository: [koolkao/tao-circular-arc-lean](https://github.com/koolkao/tao-circular-arc-lean), at commit [9caa3a4b](https://github.com/koolkao/tao-circular-arc-lean/tree/9caa3a4b6f3a6573e2c131ed03342c025069d401).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 05C15.
- In Lean Pool: [LeanPool/CircularArcChoosability](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CircularArcChoosability), from the card [LeanPool/projects/circular-arc-choosability.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/circular-arc-choosability.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/circular-arc-choosability.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/circular-arc-choosability.yaml)
- [Lean Pool at 96955412: LeanPool/CircularArcChoosability](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/CircularArcChoosability)
