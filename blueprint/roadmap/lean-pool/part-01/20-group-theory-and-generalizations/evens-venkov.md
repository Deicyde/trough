---
declaration: theorem
origin: cited
lean: HopfAlgebraCohomology.cohomologyRing_finiteType_monoidAlgebra, OMA.EV.groupEvenCentral, OMA.EV.fixedCosetFactors
statement: formalized
proof: formalized
---

# The Evens–Venkov finite-generation theorem

> For every field and finite group in a common universe, the direct sum of Ext groups of the trivial group-algebra module is a finitely generated algebra under the Yoneda product. The proof uses Sylow restriction, Shapiro compatibility, centrality of the even-degree classes, and the Evens norm polynomial. The supporting construction compares projective resolutions and uses signed tensor powers indexed by subgroup cosets.

*Quoted from the card [LeanPool/projects/evens-venkov.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/evens-venkov.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`HopfAlgebraCohomology.cohomologyRing_finiteType_monoidAlgebra`](https://leanpool.github.io/lean-pool/LeanPool/EvensVenkov.html#HopfAlgebraCohomology.cohomologyRing_finiteType_monoidAlgebra) (theorem; a main declaration), declared in [LeanPool/EvensVenkov.lean, line 31](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/EvensVenkov.lean#L31): “The graded Yoneda cohomology ring of a finite group over any field is a finitely generated algebra.” Its source, as the card gives it: “Evens (1961), Corollary 6.2, p. 236, specialized to field coefficients. See also Iyengar (2004), Theorem 7.1.”
- [`OMA.EV.groupEvenCentral`](https://leanpool.github.io/lean-pool/LeanPool/EvensVenkov/FiniteGeneration.html#OMA.EV.groupEvenCentral) (theorem; a main declaration), declared in [LeanPool/EvensVenkov/FiniteGeneration.lean, line 59](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/EvensVenkov/FiniteGeneration.lean#L59): “Classes of even degree commute with every class in the Yoneda cohomology ring.” Its source, as the card gives it: “The even-degree case of graded commutativity in Iyengar (2004), Section 6.”
- [`OMA.EV.fixedCosetFactors`](https://leanpool.github.io/lean-pool/LeanPool/EvensVenkov/FiniteGeneration.html#OMA.EV.fixedCosetFactors) (theorem; a main declaration), declared in [LeanPool/EvensVenkov/FiniteGeneration.lean, line 289](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/EvensVenkov/FiniteGeneration.lean#L289): “Each homogeneous even-degree class of a subgroup of a finite group is a root up to sign of a monic polynomial whose coefficients are restrictions of even-degree classes.” Its source, as the card gives it: “The fixed-coset norm polynomial proved in the pinned upstream Proof.lean.”

## Project

- Authors: Eonwoo Yoo.
- Source: *The cohomology ring of a finite group*, [doi:10.1090/S0002-9947-1961-0137742-1](https://doi.org/10.1090/S0002-9947-1961-0137742-1).
- Project repository: [yooeonwoo/evens-venkov-lean](https://github.com/yooeonwoo/evens-venkov-lean), at commit [66e90da9](https://github.com/yooeonwoo/evens-venkov-lean/tree/66e90da94a6b07c72b3741b8aa45448816694ddb).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 20J06, 18G15, 16E40.
- In Lean Pool: [LeanPool/EvensVenkov](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/EvensVenkov), from the card [LeanPool/projects/evens-venkov.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/evens-venkov.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/evens-venkov.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/evens-venkov.yaml)
- [Lean Pool at 96955412: LeanPool/EvensVenkov](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/EvensVenkov)
