---
declaration: theorem
origin: cited
lean: DistanceGeometry.schoenberg, DistanceGeometry.trilateration_le_two, DistanceGeometry.exists_triangle_circumcenter_orthocenter_incenter_iff, DistanceGeometry.range_points_eq_of_centers_eq
statement: formalized
proof: formalized
---

# Euclidean Distance Geometry

> Develops the basepoint-centered Gram approach to finite Euclidean distance geometry. Proves both directions of Schoenberg's characterization, including a rank-controlled factorization of positive-semidefinite matrices; proves that three affinely independent centers in Euclidean three-space determine at most two points with prescribed distances; and verifies the Cayley--Menger determinant for segments and triangles, including the triangle-area identity underlying Heron's formula. For fixed points O, H, and I in a Euclidean plane with H ≠ O, a triangle with circumcenter O, orthocenter H, and incenter I exists exactly when 2 HI² + IO² < HO² < 2 HI² + 2 IO², and its unordered vertex set is unique. The equivalent locus statement gives Guinand's theorem and its converse.

*Quoted from the card [LeanPool/projects/distance-geometry.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/distance-geometry.yaml) of [LeanPool/lean-pool](https://github.com/LeanPool/lean-pool) at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30), Apache-2.0.*

## Depends on

No dependencies are recorded: edges between declarations need Lean, and this chapter reads the source text without running it.

## Main results

The card lists 7 main results, each with its informal statement quoted from the card. The scan finds 7 of their declarations in the project's files at commit [e17b2049](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30). A found declaration links its page in Lean Pool's documentation, which Lean Pool rebuilds daily from its main branch, and its line at this commit.

- [`DistanceGeometry.schoenberg`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/SchoenbergHard.html#DistanceGeometry.schoenberg) (theorem; a main declaration), declared in [LeanPool/DistanceGeometry/SchoenbergHard.lean, line 235](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/SchoenbergHard.lean#L235): “For n at least one, a symmetric hollow n-by-n matrix is a squared-distance matrix of points in k-dimensional Euclidean space exactly when its basepoint-centered Gram matrix is positive semidefinite and has rank at most k.”
- [`DistanceGeometry.encard_setOf_forall_dist_eq_le_two`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/Trilateration.html#DistanceGeometry.encard_setOf_forall_dist_eq_le_two) (theorem), declared in [LeanPool/DistanceGeometry/Trilateration.lean, line 160](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/Trilateration.lean#L160): “In a finite-dimensional real inner-product affine space, prescribed distances to centers whose affine span has codimension one admit at most two solutions.”
- [`DistanceGeometry.trilateration_le_two`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/Trilateration.html#DistanceGeometry.trilateration_le_two) (theorem; a main declaration), declared in [LeanPool/DistanceGeometry/Trilateration.lean, line 188](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/Trilateration.lean#L188): “Three affinely independent centers in three-dimensional Euclidean space admit at most two points with any prescribed triple of distances.”
- [`DistanceGeometry.cayleyMenger_det_heron`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/CayleyMengerVolume.html#DistanceGeometry.cayleyMenger_det_heron) (theorem), declared in [LeanPool/DistanceGeometry/CayleyMengerVolume.lean, line 233](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/CayleyMengerVolume.lean#L233): “The Cayley--Menger determinant of three planar points equals minus sixteen times the squared area of their triangle.”
- [`DistanceGeometry.exists_triangle_circumcenter_orthocenter_incenter_iff`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/TriangleFromCenters.html#DistanceGeometry.exists_triangle_circumcenter_orthocenter_incenter_iff) (theorem; a main declaration), declared in [LeanPool/DistanceGeometry/TriangleFromCenters.lean, line 436](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/TriangleFromCenters.lean#L436): “In a Euclidean plane, for distinct points O and H, there is a triangle with circumcenter O, orthocenter H and incenter I if and only if 2 HI² + IO² < HO² < 2 HI² + 2 IO².” Its source, as the card gives it: “The problem and the two inequalities are in L. Euler, "Solutio facilis problematum quorundam geometricorum difficillimorum" (E325), Novi commentarii academiae scientiarum Petropolitanae 11 (1767), 103–123, § 31 (https://scholarlycommons.pacific.edu/euler-works/325/), with a third condition that is not needed.”
- [`DistanceGeometry.range_points_eq_of_centers_eq`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/TriangleFromCenters.html#DistanceGeometry.range_points_eq_of_centers_eq) (theorem; a main declaration), declared in [LeanPool/DistanceGeometry/TriangleFromCenters.lean, line 463](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/TriangleFromCenters.lean#L463): “In a Euclidean plane, two triangles with the same circumcenter, orthocenter and incenter have the same vertices, provided the circumcenter and the orthocenter are distinct.”
- [`DistanceGeometry.exists_triangle_iff_mem_orthocentroidal`](https://leanpool.github.io/lean-pool/LeanPool/DistanceGeometry/TriangleFromCenters.html#DistanceGeometry.exists_triangle_iff_mem_orthocentroidal) (theorem), declared in [LeanPool/DistanceGeometry/TriangleFromCenters.lean, line 516](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry/TriangleFromCenters.lean#L516): “For distinct points O and H of a Euclidean plane, the incenters of the triangles with circumcenter O and orthocenter H are the points strictly inside the circle whose diameter joins the centroid to H, except the midpoint of O and H.” Its source, as the card gives it: “A. P. Guinand, "Euler lines, tritangent centers, and their triangles", Amer. Math. Monthly 91 (1984), 290–300.”

## Project

- Authors: Egor Lyfar, Michel Hua.
- Source: *Remarks to Maurice Fréchet's article Sur la définition axiomatique d'une classe d'espace distanciés vectoriellement applicable sur l'espace de Hilbert* by Isaac Jacob Schoenberg, [doi:10.2307/1968654](https://doi.org/10.2307/1968654).
- Project repository: [lyfar/distance-geometry-lean](https://github.com/lyfar/distance-geometry-lean).
- Provenance: AI, which in Lean Pool's terms means its Lean proofs were “mostly produced by an AI system”.
- License: Apache-2.0.
- MSC2020: 51K05, 52C99, 15A18, 51M04.
- In Lean Pool: [LeanPool/DistanceGeometry](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry), from the card [LeanPool/projects/distance-geometry.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/distance-geometry.yaml).

## Sources

- [Lean Pool at e17b2049: LeanPool/projects/distance-geometry.yaml](https://github.com/LeanPool/lean-pool/blob/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/projects/distance-geometry.yaml)
- [Lean Pool at e17b2049: LeanPool/DistanceGeometry](https://github.com/LeanPool/lean-pool/tree/e17b20495593b6877267a3fdd9856c17959b4e30/LeanPool/DistanceGeometry)
