---
declaration: theorem
origin: cited
lean: SteinEquidissection.stein_equidissection_proved, SteinEquidissection.flow_cancellation_dvr_proved, SteinEquidissection.flow_cancellation_numberField_proved
statement: formalized
proof: formalized
---

# Stein's equidissection conjecture

> Formalizes the parity conclusion of Dmitry Krachun's theorem for balanced planar regions, extending Stein's simply connected case to regions with holes or multiple components. The proof uses cancellation for flows over discrete valuation rings with residue characteristic two, a reduction from real side coordinates to a number field, and an additive boundary identity for triangle dissections.

*Quoted from the card [LeanPool/projects/stein-equidissection.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/stein-equidissection.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SteinEquidissection.stein_equidissection_proved`](https://leanpool.github.io/lean-pool/LeanPool/SteinEquidissection/Main.html#SteinEquidissection.stein_equidissection_proved) (theorem; a main declaration), declared in [LeanPool/SteinEquidissection/Main.lean, line 106](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SteinEquidissection/Main.lean#L106): “Every equidissection of a balanced planar region uses an even number of triangles. Here a region may have holes or multiple components.” Its source, as the card gives it: “Krachun, Theorem 2. Stein's simply connected case is defined on p. 141 of doi:10.1007/s004540010021.”
- [`SteinEquidissection.flow_cancellation_dvr_proved`](https://leanpool.github.io/lean-pool/LeanPool/SteinEquidissection/FlowTheorem.html#SteinEquidissection.flow_cancellation_dvr_proved) (theorem; a main declaration), declared in [LeanPool/SteinEquidissection/FlowTheorem.lean, line 269](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SteinEquidissection/FlowTheorem.lean#L269): “For a flow on a finite loopless trivalent multigraph over a discretely valued field of residue characteristic two, assume that some vertex area is nonzero. Summing the signed vertex areas of minimum additive valuation gives a strictly larger valuation.” Its source, as the card gives it: “Extension of Krachun, Theorem 3, to discrete valuation rings with residue characteristic two.”
- [`SteinEquidissection.flow_cancellation_numberField_proved`](https://leanpool.github.io/lean-pool/LeanPool/SteinEquidissection/FlowTheorem.html#SteinEquidissection.flow_cancellation_numberField_proved) (theorem; a main declaration), declared in [LeanPool/SteinEquidissection/FlowTheorem.lean, line 308](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SteinEquidissection/FlowTheorem.lean#L308): “Given a flow valued in pairs of elements of a number field on a finite loopless trivalent multigraph, assume that some signed vertex area is nonzero. At a prime over two in the ring of integers, summing the signed vertex areas of minimum additive valuation gives a strictly larger valuation.” Its source, as the card gives it: “Krachun, Theorem 3.”

## Project

- Authors: Eonwoo Yoo.
- Source: *A Proof of Stein's Equidissection Conjecture* by Dmitry Krachun, [arXiv:2611.20240](https://arxiv.org/abs/2611.20240).
- Project repository: [yooeonwoo/stein-equidissection-lean](https://github.com/yooeonwoo/stein-equidissection-lean), at commit [a0c4d0ef](https://github.com/yooeonwoo/stein-equidissection-lean/tree/a0c4d0ef5c0a93eb4d96055cb41225d4ceed7a7f).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 52C20, 05C21, 12J20.
- In Lean Pool: [LeanPool/SteinEquidissection](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SteinEquidissection), from the card [LeanPool/projects/stein-equidissection.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/stein-equidissection.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/stein-equidissection.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/stein-equidissection.yaml)
- [Lean Pool at 96955412: LeanPool/SteinEquidissection](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/SteinEquidissection)
