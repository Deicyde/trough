---
declaration: def
origin: cited
lean: CategoryTheory.FactorizationSystemCharacterization, CategoryTheory.factorization_iso_is_unique_slice
statement: formalized
---

# Factorization Systems

> Formalizes factorization systems, orthogonality, orthogonal complements, and the standard construction from weak factorization plus orthogonality.

*Quoted from the card [LeanPool/projects/factorizationsystems.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/factorizationsystems.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 5 main results, each with its informal statement quoted from the card. The scan finds 4 of their declarations in the project's files at commit [96955412](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`CategoryTheory.FactorizationSystem`](https://leanpool.github.io/lean-pool/LeanPool/FactorizationSystems/Basic.html#CategoryTheory.FactorizationSystem) (structure), declared in [LeanPool/FactorizationSystems/Basic.lean, line 29](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FactorizationSystems/Basic.lean#L29): “Defines factorization systems on a category with specified left and right classes.”
- [`CategoryTheory.FactorizationSystemCharacterization`](https://leanpool.github.io/lean-pool/LeanPool/FactorizationSystems/Characterization.html#CategoryTheory.FactorizationSystemCharacterization) (def; a main declaration), declared in [LeanPool/FactorizationSystems/Characterization.lean, line 286](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FactorizationSystems/Characterization.lean#L286): “Constructs a factorization system from repleteness, weak factorizations, and orthogonality.”
- [`CategoryTheory.orthogonal`](https://leanpool.github.io/lean-pool/LeanPool/FactorizationSystems/Orthogonality.html#CategoryTheory.orthogonal) (structure), declared in [LeanPool/FactorizationSystems/Orthogonality.lean, line 93](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FactorizationSystems/Orthogonality.lean#L93): “Defines orthogonality of two morphisms by existence and uniqueness of diagonal fillers.”
- `CategoryTheory.right_orthogonal_complement`, which the scan does not find declared in the project's files at this commit: “Defines the right orthogonal complement of a morphism property.”
- [`CategoryTheory.factorization_iso_is_unique_slice`](https://leanpool.github.io/lean-pool/LeanPool/FactorizationSystems/Basic.html#CategoryTheory.factorization_iso_is_unique_slice) (lemma; a main declaration), declared in [LeanPool/FactorizationSystems/Basic.lean, line 204](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FactorizationSystems/Basic.lean#L204): “The intermediate factorizations of a morphism in the slice have a unique isomorphism commuting with the structure maps.”

## Project

- Authors: Ivan Kobe.
- Source: *Category Theory in Context* by Emily Riehl, [https://emilyriehl.github.io/files/context.pdf](https://emilyriehl.github.io/files/context.pdf).
- Project repository: [ivankobe/FactorizationSystems](https://github.com/ivankobe/FactorizationSystems).
- Provenance: human, which in Lean Pool's terms means its Lean proofs were “written by people”.
- License: MIT, under which the project was published; Lean Pool redistributes it under Apache-2.0, keeping its copyright line: “Copyright (c) 2024 ivankobe”.
- MSC2020: 18A32, 18A40.
- In Lean Pool: [LeanPool/FactorizationSystems](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FactorizationSystems), from the card [LeanPool/projects/factorizationsystems.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/factorizationsystems.yaml).

## Sources

- [Lean Pool at 96955412: LeanPool/projects/factorizationsystems.yaml](https://github.com/LeanPool/lean-pool/blob/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/projects/factorizationsystems.yaml)
- [Lean Pool at 96955412: LeanPool/FactorizationSystems](https://github.com/LeanPool/lean-pool/tree/96955412ac2930de8a5250bc25bc1147a141f2dc/LeanPool/FactorizationSystems)
