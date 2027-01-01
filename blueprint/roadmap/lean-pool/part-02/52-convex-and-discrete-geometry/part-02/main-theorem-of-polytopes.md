---
declaration: theorem
origin: cited
lean: MainTheoremOfPolytopes, EulerRelation.sum_neg_one_pow_mul_faceCount_convexHull, EulerRelation.ncard_extremePoints_add_faceCount_two
statement: formalized
proof: formalized
---

# The main theorem of polytopes and Euler's relation

> Formalizes the Minkowski–Weyl theorem — the equivalence between V-polytopes (convex hulls of finite point sets) and bounded H-polytopes (finite intersections of half-spaces) in a finite-dimensional real vector space. The Euler development proves an alternating-dimension identity for finite relatively open convex partitions of nonempty compact convex sets by parallel sections and induction on dimension. It identifies the faces of a bounded intersection of half-spaces with the cells determined by the active constraints. The resulting face count transfers to finite convex hulls and gives V + F = E + 2 for full-dimensional three-polytopes. The pooled KalaiD5 development already proves equivalent Euler identities by counting faces by rank.

*Quoted from the card [LeanPool/projects/main-theorem-of-polytopes.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/main-theorem-of-polytopes.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 6 main results, each with its informal statement quoted from the card. The scan finds 6 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`MainTheoremOfPolytopes`](https://leanpool.github.io/lean-pool/LeanPool/Polytopes/MainTheorem.html#MainTheoremOfPolytopes) (theorem; a main declaration), declared in [LeanPool/Polytopes/MainTheorem.lean, line 493](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes/MainTheorem.lean#L493): “The Minkowski–Weyl theorem — a set is a V-polytope iff it is a bounded H-polytope.” Its source, as the card gives it: “G. M. Ziegler, Lectures on Polytopes, GTM 152, Springer, 1995, Theorem 1.1.”
- [`Vpolytope_of_Hpolytope`](https://leanpool.github.io/lean-pool/LeanPool/Polytopes/MainTheorem.html#Vpolytope_of_Hpolytope) (lemma), declared in [LeanPool/Polytopes/MainTheorem.lean, line 347](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes/MainTheorem.lean#L347): “Every bounded H-polytope (finite intersection of half-spaces) is the convex hull of a finite point set.”
- [`EulerRelation.sum_neg_one_pow_mul_faceCount_convexHull`](https://leanpool.github.io/lean-pool/LeanPool/Polytopes/EulerRelation.html#EulerRelation.sum_neg_one_pow_mul_faceCount_convexHull) (theorem; a main declaration), declared in [LeanPool/Polytopes/EulerRelation.lean, line 373](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes/EulerRelation.lean#L373): “For a nonempty finite set S in a finite-dimensional real inner product space, the sum over d of (−1)^d times the number of nonempty d-dimensional faces of the convex hull of S, the convex hull itself included, is 1.” Its source, as the card gives it: “J. Lawrence, "A short proof of Euler's relation for convex polytopes", Canad. Math. Bull. 40 (1997), 471–474, doi:10.4153/CMB-1997-056-4, for the statement and its history. The proof here is a different one.”
- [`EulerRelation.ncard_extremePoints_add_faceCount_two`](https://leanpool.github.io/lean-pool/LeanPool/Polytopes/EulerRelation.html#EulerRelation.ncard_extremePoints_add_faceCount_two) (theorem; a main declaration), declared in [LeanPool/Polytopes/EulerRelation.lean, line 382](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes/EulerRelation.lean#L382): “In dimension three, if the convex hull of a finite set has nonempty interior, its extreme points and its two-dimensional faces together exceed its one-dimensional faces by two.” Its source, as the card gives it: “L. Euler, "Elementa doctrinae solidorum" (E230), Novi Commentarii academiae scientiarum Petropolitanae 4 (1758), 109–140, Proposition IV (https://scholarlycommons.pacific.edu/euler-works/230/), where the proof is left open.”
- [`EulerRelation.sum_neg_one_pow_mul_faceCount_halfspaceInter`](https://leanpool.github.io/lean-pool/LeanPool/Polytopes/EulerRelation.html#EulerRelation.sum_neg_one_pow_mul_faceCount_halfspaceInter) (theorem), declared in [LeanPool/Polytopes/EulerRelation.lean, line 288](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes/EulerRelation.lean#L288): “Euler's relation for every nonempty bounded intersection of finitely many half-spaces in a finite-dimensional real normed space.”
- [`EulerRelation.sum_neg_one_pow_finrank_eq_one`](https://leanpool.github.io/lean-pool/LeanPool/Polytopes/EulerCharacteristic.html#EulerRelation.sum_neg_one_pow_finrank_eq_one) (theorem), declared in [LeanPool/Polytopes/EulerCharacteristic.lean, line 240](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes/EulerCharacteristic.lean#L240): “If a nonempty compact convex set in a finite-dimensional real normed space is partitioned into finitely many relatively open convex pieces, the sum of (−1)^dim over the pieces is 1.”

## Project

- Authors: Jun Kwon, Michel Hua.
- Source: *Main theorem of polytopes*.
- Project repository: [Jun2M/Main-theorem-of-polytopes](https://github.com/Jun2M/Main-theorem-of-polytopes).
- Provenance: mix, which in Lean Pool's terms means people and AI “both contributed substantially” to its Lean proofs.
- License: Apache-2.0.
- MSC2020: 52B11, 52B05, 52A20.
- In Lean Pool: [LeanPool/Polytopes](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes), from the card [LeanPool/projects/main-theorem-of-polytopes.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/main-theorem-of-polytopes.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/main-theorem-of-polytopes.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/main-theorem-of-polytopes.yaml)
- [Lean Pool at e17b2049: LeanPool/Polytopes](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/Polytopes)
