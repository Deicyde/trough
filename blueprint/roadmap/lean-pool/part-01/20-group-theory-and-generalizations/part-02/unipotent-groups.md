---
declaration: theorem
origin: cited
lean: LeanPool.UnipotentGroups.isIteratedGaExtension_of_unipotent, LeanPool.UnipotentGroups.isIteratedGaExtension_of_isDomain, LeanPool.UnipotentGroups.isDomain_of_connectedSpace, LeanPool.UnipotentGroups.exists_addMod_of_unipotent, LeanPool.UnipotentGroups.exists_saturated_step, LeanPool.UnipotentGroups.exists_additive_relation, LeanPool.UnipotentGroups.mem_range_of_isAlgebraic
statement: formalized
proof: formalized
---

# Smooth connected unipotent groups are successive extensions of the additive group

> Let G be a smooth connected unipotent affine group of finite type over an algebraically closed field k, of any characteristic. It is proved that G is a successive extension of additive groups G_a. The groups are given by their commutative Hopf algebras, and unipotence is the property defined in Tau Ceti: every geometric point acts unipotently in every finite-dimensional representation. The successive extensions are defined inductively from the trivial group by exact sequences 1 -> G_a -> G -> H -> 1, where G -> H is faithfully flat and G_a is its kernel. The proof builds the coordinate ring A of G as a tower of polynomial Hopf subalgebras B[a]. At each step the element a is chosen so that B[a] is saturated, that is, contains the elements of A which are algebraic over it and additive modulo its tensor square; in characteristic p the choice uses the Euclidean algorithm for additive polynomials. The theorem is classical.

*Quoted from the card [LeanPool/projects/unipotent-groups.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/unipotent-groups.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanPool.UnipotentGroups.isIteratedGaExtension_of_unipotent`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Main.html#LeanPool.UnipotentGroups.isIteratedGaExtension_of_unipotent) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Main.lean, line 336](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Main.lean#L336): “Over an algebraically closed field, of any characteristic, a smooth connected unipotent affine group of finite type is a successive extension of groups G_a: it is obtained from the trivial group by finitely many exact sequences 1 -> G_a -> G -> H -> 1, up to isomorphism.”
- [`LeanPool.UnipotentGroups.isIteratedGaExtension_of_isDomain`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Main.html#LeanPool.UnipotentGroups.isIteratedGaExtension_of_isDomain) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Main.lean, line 232](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Main.lean#L232): “The same conclusion for a unipotent affine group of finite type whose coordinate ring is a domain.”
- [`LeanPool.UnipotentGroups.isDomain_of_connectedSpace`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Main.html#LeanPool.UnipotentGroups.isDomain_of_connectedSpace) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Main.lean, line 274](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Main.lean#L274): “The coordinate ring of a connected reduced affine group of finite type over an algebraically closed field is a domain.”
- [`LeanPool.UnipotentGroups.exists_addMod_of_unipotent`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Main.html#LeanPool.UnipotentGroups.exists_addMod_of_unipotent) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Main.lean, line 170](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Main.lean#L170): “Let G = Spec A be a reduced unipotent affine group of finite type over an algebraically closed field, and let j : B -> A be a morphism of Hopf algebras which is not surjective. Some element a of A outside the image of j has its defect of additivity (the comultiplication of a, minus a ⊗ 1 and 1 ⊗ a) in the image of B ⊗ B.”
- [`LeanPool.UnipotentGroups.exists_saturated_step`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Saturated.html#LeanPool.UnipotentGroups.exists_saturated_step) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Saturated.lean, line 479](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Saturated.lean#L479): “Let B ⊆ A be finite-type commutative Hopf algebras over an algebraically closed field. Assume A and B ⊗ B are domains. The subalgebra B is saturated if it contains every element of A which is algebraic over B and has its defect of additivity in B ⊗ B. If B is saturated and some element of A outside B has its defect in B ⊗ B, there is such an element a which is transcendental over B and for which the Hopf subalgebra B[a] is saturated.”
- [`LeanPool.UnipotentGroups.exists_additive_relation`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Relation.html#LeanPool.UnipotentGroups.exists_additive_relation) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Relation.lean, line 232](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Relation.lean#L232): “Let B ⊆ A be finite-type commutative Hopf algebras over an algebraically closed field of characteristic p, with A a domain. An element c of A which is algebraic over B and has its defect of additivity in B ⊗ B satisfies a relation c^(p^m) + sum over i < m of γ_i c^(p^i) in B, with constant coefficients γ_i.”
- [`LeanPool.UnipotentGroups.mem_range_of_isAlgebraic`](https://leanpool.github.io/lean-pool/LeanPool/UnipotentGroups/Relation.html#LeanPool.UnipotentGroups.mem_range_of_isAlgebraic) (theorem; a main declaration), declared in [LeanPool/UnipotentGroups/Relation.lean, line 316](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups/Relation.lean#L316): “Let B ⊆ A be finite-type commutative Hopf algebras over an algebraically closed field of characteristic zero, with A a domain. An element of A which is algebraic over B and has its defect of additivity in B ⊗ B belongs to B.”

## Project

- Authors: Michel Hua.
- Source: *J. S. Milne, Algebraic Groups, version 2.00 (2015), 15.55 and 15.57* by James S. Milne, [https://www.jmilne.org/math/CourseNotes/iAG200.pdf](https://www.jmilne.org/math/CourseNotes/iAG200.pdf).
- Project repository: [Commutator-IO/GrothendieckArchivesProofs](https://github.com/Commutator-IO/GrothendieckArchivesProofs), at commit [c2ad4312](https://github.com/Commutator-IO/GrothendieckArchivesProofs/tree/c2ad43129afde9d48e30896f2670661255f8b3ba).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 20G15, 14L17, 16T05.
- In Lean Pool: [LeanPool/UnipotentGroups](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups), from the card [LeanPool/projects/unipotent-groups.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/unipotent-groups.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/unipotent-groups.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/unipotent-groups.yaml)
- [Lean Pool at e17b2049: LeanPool/UnipotentGroups](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/UnipotentGroups)
