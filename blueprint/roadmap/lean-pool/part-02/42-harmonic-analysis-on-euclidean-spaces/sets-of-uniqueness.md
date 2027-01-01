---
declaration: theorem
origin: cited
lean: SetsOfUniqueness.isSetOfUniqueness_of_forall_isClosed_subset, SetsOfUniqueness.isSetOfUniqueness_iUnion_of_borel, Uniq.isSetOfUniqueness_union_iUnion_of_borel
statement: formalized
proof: formalized
---

# The Interior and Union Problems for sets of uniqueness

> A set of the circle is a set of uniqueness for trigonometric series if all of its closed subsets are sets of uniqueness. Countable unions of Borel sets of uniqueness are sets of uniqueness, even after adjoining one arbitrary set of uniqueness. The proofs develop Fourier-analytic support and localization for pseudofunctions, use an analytic splitting argument, and apply Borel determinacy.

*Quoted from the card [LeanPool/projects/sets-of-uniqueness.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sets-of-uniqueness.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`SetsOfUniqueness.isSetOfUniqueness_of_forall_isClosed_subset`](https://leanpool.github.io/lean-pool/LeanPool/SetsOfUniqueness/InteriorSolution.html#SetsOfUniqueness.isSetOfUniqueness_of_forall_isClosed_subset) (theorem; a main declaration), declared in [LeanPool/SetsOfUniqueness/InteriorSolution.lean, line 27](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SetsOfUniqueness/InteriorSolution.lean#L27): “Every subset of the circle all of whose closed subsets are sets of uniqueness is a set of uniqueness.” Its source, as the card gives it: “Theorem A of Burton's paper.”
- [`SetsOfUniqueness.isSetOfUniqueness_iUnion_of_borel`](https://leanpool.github.io/lean-pool/LeanPool/SetsOfUniqueness/UnionSolution.html#SetsOfUniqueness.isSetOfUniqueness_iUnion_of_borel) (theorem; a main declaration), declared in [LeanPool/SetsOfUniqueness/UnionSolution.lean, line 27](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SetsOfUniqueness/UnionSolution.lean#L27): “A countable union of Borel sets of uniqueness on the circle is a set of uniqueness.” Its source, as the card gives it: “Theorem B of Burton's paper and the upstream UnionSolution.lean.”
- [`Uniq.isSetOfUniqueness_union_iUnion_of_borel`](https://leanpool.github.io/lean-pool/LeanPool/SetsOfUniqueness/Union.html#Uniq.isSetOfUniqueness_union_iUnion_of_borel) (theorem; a main declaration), declared in [LeanPool/SetsOfUniqueness/Union.lean, line 68](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SetsOfUniqueness/Union.lean#L68): “Adjoining a countable union of Borel sets of uniqueness to any set of uniqueness yields a set of uniqueness.” Its source, as the card gives it: “Theorem B of Burton's paper and the upstream Uniq/Union.lean.”

## Project

- Authors: Peter Burton.
- Source: *The Interior Problem and the Union Problem for sets of uniqueness*, [https://hexagonmath.org/pdf/2612.10825v1](https://hexagonmath.org/pdf/2612.10825v1).
- Project repository: [peterburton1728/sets-of-uniqueness](https://github.com/peterburton1728/sets-of-uniqueness), at commit [762cddb5](https://github.com/peterburton1728/sets-of-uniqueness/tree/762cddb5aaeb65099762cb79339ad09fcd1a2565).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 42A63, 03E15.
- In Lean Pool: [LeanPool/SetsOfUniqueness](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SetsOfUniqueness), from the card [LeanPool/projects/sets-of-uniqueness.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sets-of-uniqueness.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/sets-of-uniqueness.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/sets-of-uniqueness.yaml)
- [Lean Pool at e17b2049: LeanPool/SetsOfUniqueness](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/SetsOfUniqueness)
