---
declaration: theorem
origin: cited
lean: WhiteheadDirect.nullhomotopic_of_subcomplex_of_contractible, WhiteheadDirect.corollaryB, WhiteheadDirect.whitehead
statement: formalized
proof: formalized
---

# Whitehead asphericity and local indicability

> Formalizes the Whitehead asphericity conjecture for subcomplexes of Hausdorff CW complexes of dimension at most two. It also proves the stronger nullhomotopy and local-indicability results of the authors' preprint, using a formalized identity-matrix case of solvability of equations over groups.

*Quoted from the card [LeanPool/projects/whitehead-asphericity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/whitehead-asphericity.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 3 main results, each with its informal statement quoted from the card. The scan finds 3 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`WhiteheadDirect.nullhomotopic_of_subcomplex_of_contractible`](https://leanpool.github.io/lean-pool/LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.html#WhiteheadDirect.nullhomotopic_of_subcomplex_of_contractible) (theorem; a main declaration), declared in [LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.lean, line 30](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.lean#L30): “Every map from a finite connected Hausdorff two-dimensional CW complex with trivial rationalized fundamental-group abelianization to a subcomplex of a contractible Hausdorff two-complex is nullhomotopic. The rationalized-abelianization formulation expresses the homology hypothesis used in the preprint.” Its source, as the card gives it: “Bartholdi, Ionin, Kuzminskiy and Mikhailov, Theorem A.”
- [`WhiteheadDirect.corollaryB`](https://leanpool.github.io/lean-pool/LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.html#WhiteheadDirect.corollaryB) (theorem; a main declaration), declared in [LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.lean, line 43](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.lean#L43): “Every subcomplex of a contractible Hausdorff two-complex is aspherical and has locally indicable fundamental group at every base point.” Its source, as the card gives it: “Bartholdi, Ionin, Kuzminskiy and Mikhailov, Corollary B, extended componentwise to arbitrary subcomplexes.”
- [`WhiteheadDirect.whitehead`](https://leanpool.github.io/lean-pool/LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.html#WhiteheadDirect.whitehead) (theorem; a main declaration), declared in [LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.lean, line 50](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhiteheadAsphericity/WhiteheadDirect/Whitehead.lean#L50): “Every subcomplex of an aspherical Hausdorff two-complex is aspherical and the kernel of the induced fundamental-group homomorphism is locally indicable at every base point.” Its source, as the card gives it: “Bartholdi, Ionin, Kuzminskiy and Mikhailov, Corollary C, extended componentwise to arbitrary subcomplexes and ambient complexes.”

## Project

- Authors: Vasily Ionin.
- Source: *On the Whitehead asphericity conjecture*, [arXiv:2612.22493](https://arxiv.org/abs/2612.22493).
- Project repository: [madoka-wizard/whitehead-conjecture](https://github.com/madoka-wizard/whitehead-conjecture), at commit [16729266](https://github.com/madoka-wizard/whitehead-conjecture/tree/16729266c77cd8480919bcfce69f2f8c32a479bd).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 57K20, 57M05, 20F05, 55P20.
- In Lean Pool: [LeanPool/WhiteheadAsphericity](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhiteheadAsphericity), from the card [LeanPool/projects/whitehead-asphericity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/whitehead-asphericity.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/whitehead-asphericity.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/whitehead-asphericity.yaml)
- [Lean Pool at e17b2049: LeanPool/WhiteheadAsphericity](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/WhiteheadAsphericity)
