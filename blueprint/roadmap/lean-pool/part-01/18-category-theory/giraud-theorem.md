---
declaration: theorem
origin: cited
lean: LeanPool.GiraudTheorem.giraudAxioms_iff_exists_sheaf, LeanPool.GiraudTheorem.giraudAxioms_iff_exists_presheaf, LeanPool.GiraudTheorem.restrictedYoneda_reflective, LeanPool.GiraudTheorem.giraudAxioms_of_reflective, LeanPool.GiraudTheorem.giraudAxioms_sheaf, LeanPool.GiraudTheorem.GiraudAxioms.of_equivalence, LeanPool.GiraudTheorem.GiraudAxioms.balanced, LeanPool.GiraudTheorem.GiraudAxioms.glue, LeanPool.GiraudTheorem.isUniversalColimit_presheaf, LeanPool.GiraudTheorem.isPullback_presheaf
statement: formalized
proof: formalized
---

# Giraud's theorem

> Giraud's theorem characterizes the categories of sheaves of sets on small sites. A category E with morphisms in Type v satisfies Giraud's axioms if it has finite limits, if it has small coproducts, which are universal and disjoint, if its equivalence relations are universally effective, and if it has a small separating family of objects. It is proved that E satisfies these axioms if and only if it is equivalent to the category of sheaves of sets on a small site, and if and only if it is a reflective full subcategory, with left exact reflection, of the category of presheaves of sets on a small category. For every small separating full subcategory C, the functor from E to the presheaves on C is fully faithful and has a left exact left adjoint; the topology on C is the one of the epimorphic families. The steps of the proof include the facts that a category satisfying the axioms is balanced, that its morphisms can be glued along a small jointly epimorphic family, that the colimits of presheaves of sets are universal, and that the equivalence relations between presheaves are effective. These results are classical.

*Quoted from the card [LeanPool/projects/giraud-theorem.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/giraud-theorem.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 10 main results, each with its informal statement quoted from the card. The scan finds 10 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`LeanPool.GiraudTheorem.giraudAxioms_iff_exists_sheaf`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Main.html#LeanPool.GiraudTheorem.giraudAxioms_iff_exists_sheaf) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Main.lean, line 77](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Main.lean#L77): “A category satisfies Giraud's axioms if and only if it is equivalent to the category of sheaves of sets on a small site.”
- [`LeanPool.GiraudTheorem.giraudAxioms_iff_exists_presheaf`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Main.html#LeanPool.GiraudTheorem.giraudAxioms_iff_exists_presheaf) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Main.lean, line 88](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Main.lean#L88): “A category satisfies Giraud's axioms if and only if it admits a fully faithful functor to the category of presheaves of sets on a small category, with a left exact left adjoint.”
- [`LeanPool.GiraudTheorem.restrictedYoneda_reflective`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Main.html#LeanPool.GiraudTheorem.restrictedYoneda_reflective) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Main.lean, line 43](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Main.lean#L43): “If E satisfies Giraud's axioms and i from C to E is a fully faithful functor from a small category whose image is separating, the functor X -> Hom(i(-), X) from E to the presheaves on C is fully faithful and has a left exact left adjoint.”
- [`LeanPool.GiraudTheorem.giraudAxioms_of_reflective`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Reflective.html#LeanPool.GiraudTheorem.giraudAxioms_of_reflective) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Reflective.lean, line 49](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Reflective.lean#L49): “A reflective full subcategory of a category of presheaves of sets on a small category satisfies Giraud's axioms if the reflection is left exact.”
- [`LeanPool.GiraudTheorem.giraudAxioms_sheaf`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Main.html#LeanPool.GiraudTheorem.giraudAxioms_sheaf) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Main.lean, line 64](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Main.lean#L64): “The category of sheaves of sets on a small site satisfies Giraud's axioms.”
- [`LeanPool.GiraudTheorem.GiraudAxioms.of_equivalence`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Main.html#LeanPool.GiraudTheorem.GiraudAxioms.of_equivalence) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Main.lean, line 97](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Main.lean#L97): “Giraud's axioms pass through an equivalence of categories.”
- [`LeanPool.GiraudTheorem.GiraudAxioms.balanced`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Local.html#LeanPool.GiraudTheorem.GiraudAxioms.balanced) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Local.lean, line 108](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Local.lean#L108): “In a category satisfying Giraud's axioms, a monomorphism which is an epimorphism is an isomorphism.”
- [`LeanPool.GiraudTheorem.GiraudAxioms.glue`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Local.html#LeanPool.GiraudTheorem.GiraudAxioms.glue) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Local.lean, line 291](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Local.lean#L291): “In a category satisfying Giraud's axioms, a family of morphisms Y_j -> T which agree on all the common refinements of a small jointly epimorphic family Y_j -> X comes from a morphism X -> T.”
- [`LeanPool.GiraudTheorem.isUniversalColimit_presheaf`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Presheaf.html#LeanPool.GiraudTheorem.isUniversalColimit_presheaf) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Presheaf.lean, line 159](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Presheaf.lean#L159): “The colimits of presheaves of sets on a small category are universal.”
- [`LeanPool.GiraudTheorem.isPullback_presheaf`](https://leanpool.github.io/lean-pool/LeanPool/GiraudTheorem/Presheaf.html#LeanPool.GiraudTheorem.isPullback_presheaf) (theorem; a main declaration), declared in [LeanPool/GiraudTheorem/Presheaf.lean, line 183](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem/Presheaf.lean#L183): “An equivalence relation between presheaves of sets on a small category is the kernel pair of its coequalizer.”

## Project

- Authors: Michel Hua.
- Source: *M. Artin, A. Grothendieck, J.-L. Verdier, Théorie des topos et cohomologie étale des schémas, tome 1, Lecture Notes in Mathematics 269, Exposé IV, Théorème 1.2* by Michael Artin, Alexander Grothendieck, Jean-Louis Verdier, [doi:10.1007/BFb0081551](https://doi.org/10.1007/BFb0081551).
- Project repository: [Commutator-IO/GrothendieckArchivesProofs](https://github.com/Commutator-IO/GrothendieckArchivesProofs).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 18F10, 18B25, 18F20.
- In Lean Pool: [LeanPool/GiraudTheorem](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem), from the card [LeanPool/projects/giraud-theorem.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/giraud-theorem.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/giraud-theorem.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/giraud-theorem.yaml)
- [Lean Pool at e17b2049: LeanPool/GiraudTheorem](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/GiraudTheorem)
