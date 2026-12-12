---
declaration: theorem
origin: cited
lean: KochenSpecker.kochen_specker, KochenSpecker.not_isValuation, KochenSpecker.kochen_specker_of_four_le
statement: formalized
proof: formalized
---

# The Kochen–Specker theorem in every finite dimension

> Rules out Boolean valuations that mark exactly one vector in each orthonormal basis of a real or complex inner product space of dimension at least three. The proof checks a case-split certificate for Peres's rays, propagates nonexistence by restriction to orthogonal complements, and includes a second proof from Cabello's parity construction beginning in dimension four.

*Quoted from the card [LeanPool/projects/kochen-specker.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/kochen-specker.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`KochenSpecker.kochen_specker`](https://leanpool.github.io/lean-pool/LeanPool/KochenSpecker/Main.html#KochenSpecker.kochen_specker) (theorem; a main declaration), declared in [LeanPool/KochenSpecker/Main.lean, line 64](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KochenSpecker/Main.lean#L64): “In Euclidean dimension d ≥ 3 over an RCLike field, no Boolean map marks exactly one vector in each orthonormal basis.” Its source, as the card gives it: “Kochen and Specker, Theorem 1, for the real dimension-three obstruction; Peres, DOI 10.1088/0305-4470/24/4/003, for the 33-ray configuration.”
- [`KochenSpecker.not_isValuation`](https://leanpool.github.io/lean-pool/LeanPool/KochenSpecker/Main.html#KochenSpecker.not_isValuation) (theorem; a main declaration), declared in [LeanPool/KochenSpecker/Main.lean, line 57](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KochenSpecker/Main.lean#L57): “The same nonexistence holds in any inner product space of finite dimension d ≥ 3 over an RCLike field.” Its source, as the card gives it: “Imported formalization, with the dimension-three certificate propagated by orthogonal-complement restriction.”
- [`KochenSpecker.kochen_specker_of_four_le`](https://leanpool.github.io/lean-pool/LeanPool/KochenSpecker/Main.html#KochenSpecker.kochen_specker_of_four_le) (theorem; a main declaration), declared in [LeanPool/KochenSpecker/Main.lean, line 71](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KochenSpecker/Main.lean#L71): “Cabello's four-dimensional configuration yields the Euclidean nonexistence result for every d ≥ 4 by a parity argument and dimension propagation.” Its source, as the card gives it: “Cabello, Estebaranz, and García-Alcaine, DOI 10.1016/0375-9601(96)00134-X, for the four-dimensional configuration.”

## Project

- Authors: Zayn Blore.
- Source: *The Problem of Hidden Variables in Quantum Mechanics*, [doi:10.1512/iumj.1968.17.17004](https://doi.org/10.1512/iumj.1968.17.17004).
- Project repository: [zblore/kochen-specker-lean](https://github.com/zblore/kochen-specker-lean), at commit [a9f552a1](https://github.com/zblore/kochen-specker-lean/tree/a9f552a11188809b15ba14ef2db5a2a8ecd3c83b).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 81P13, 46C05.
- In Lean Pool: [LeanPool/KochenSpecker](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KochenSpecker), from the card [LeanPool/projects/kochen-specker.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/kochen-specker.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/kochen-specker.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/kochen-specker.yaml)
- [Lean Pool at 96955412: LeanPool/KochenSpecker](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/KochenSpecker)
