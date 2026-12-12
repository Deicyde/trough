---
declaration: theorem
origin: cited
lean: LPP.NoThreeGeodesics.all_directed_geodesics_are_busemann, LPP.NoThreeGeodesics.exists_multiplicity_event, LPP.NoThreeGeodesics.at_most_two_geodesics_in_each_direction
statement: formalized
proof: formalized
---

# Geodesics with a common direction in the planar corner growth model

> Classifies face-directed semi-infinite geodesics in directed last-passage percolation with i.i.d. site weights through the two extreme Busemann cocycles. For atomless weights, one shift-invariant event works for all roots and faces. Every geodesic into an interior face is its leftmost or rightmost geodesic. The two can coincide. The supporting development constructs the direction-indexed Busemann process and proves existence, uniqueness, and differentiability of the shape function.

*Quoted from the card [LeanPool/projects/lpp-common-direction.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/lpp-common-direction.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LPP.NoThreeGeodesics.all_directed_geodesics_are_busemann`](https://leanpool.github.io/lean-pool/LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/AllDirectedGeodesicsAreBusemann.html#LPP.NoThreeGeodesics.all_directed_geodesics_are_busemann) (theorem; a main declaration), declared in [LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/AllDirectedGeodesicsAreBusemann.lean, line 32](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/AllDirectedGeodesicsAreBusemann.lean#L32): “For a nondegenerate i.i.d. site-weight law satisfying the split moment hypotheses, given its differentiable shape and direction-indexed Busemann process, a single shift-invariant event of probability one has the following property. For each interior direction and each root, every face-directed semi-infinite geodesic follows one of the two extreme Busemann cocycles of that face. The weight law may have atoms.” Its source, as the card gives it: “Janjigian–Rassoul-Agha–Seppäläinen, arXiv:2612.13572v1, Theorem 4.1.”
- [`LPP.NoThreeGeodesics.exists_multiplicity_event`](https://leanpool.github.io/lean-pool/LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/ExistsMultiplicityEvent.html#LPP.NoThreeGeodesics.exists_multiplicity_event) (theorem; a main declaration), declared in [LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/ExistsMultiplicityEvent.lean, line 33](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/ExistsMultiplicityEvent.lean#L33): “For an atomless site-weight law under the same hypotheses and with the same shape and process inputs, every shift-invariant event of probability one admits a shift-invariant subevent of probability one carrying all four path multiplicity and tie conclusions, simultaneously for all faces and roots.” Its source, as the card gives it: “Janjigian–Rassoul-Agha–Seppäläinen, arXiv:2612.13572v1, Theorem 4.2.”
- [`LPP.NoThreeGeodesics.at_most_two_geodesics_in_each_direction`](https://leanpool.github.io/lean-pool/LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/AtMostTwoGeodesicsInEachDirection.html#LPP.NoThreeGeodesics.at_most_two_geodesics_in_each_direction) (theorem; a main declaration), declared in [LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/AtMostTwoGeodesicsInEachDirection.lean, line 34](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LPPCommonDirection/NoThreeGeodesics/Frozen/AtMostTwoGeodesicsInEachDirection.lean#L34): “On the multiplicity event, each lattice root has at most two semi-infinite geodesics in any fixed direction of the closed unit segment, including either axis direction.” Its source, as the card gives it: “Janjigian–Rassoul-Agha–Seppäläinen, arXiv:2612.13572v1, Corollary 4.3.”

## Project

- Authors: Christopher Janjigian, Firas Rassoul-Agha, Timo Seppäläinen.
- Source: *Geodesics with a common direction in the planar corner growth model*, [arXiv:2612.13572](https://arxiv.org/abs/2612.13572), [https://arxiv.org/abs/2612.13572v1](https://arxiv.org/abs/2612.13572v1).
- Project repository: [cjanjigi/LPP](https://github.com/cjanjigi/LPP), at commit [c7414d7e](https://github.com/cjanjigi/LPP/tree/c7414d7e3ae6bd5e07ed91727f11de3123630278).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 60K35, 60K37, 82B43, 82D60.
- In Lean Pool: [LeanPool/LPPCommonDirection](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LPPCommonDirection), from the card [LeanPool/projects/lpp-common-direction.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/lpp-common-direction.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/lpp-common-direction.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/lpp-common-direction.yaml)
- [Lean Pool at 96955412: LeanPool/LPPCommonDirection](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/LPPCommonDirection)
