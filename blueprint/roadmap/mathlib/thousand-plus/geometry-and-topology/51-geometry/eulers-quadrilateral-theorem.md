# Euler's quadrilateral theorem

**Euler's quadrilateral theorem**: for any four points, the sum of the squares of the four
sides of the quadrilateral `a b c d` equals the sum of the squares of the two diagonals, plus
four times the square of the distance between the midpoints of the diagonals.

```lean
EuclideanGeometry.dist_sq_add_dist_sq_add_dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_add_four_mul_dist_sq.{u_1,
    u_2}
  {V : Type u_1} {P : Type u_2} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P]
  [NormedAddTorsor V P] (a b c d : P) :
  dist a b ^ 2 + dist b c ^ 2 + dist c d ^ 2 + dist d a ^ 2 =
    dist a c ^ 2 + dist b d ^ 2 + 4 * dist (midpoint ℝ a c) (midpoint ℝ b d) ^ 2
```

## Depends on

- [Affine function](../../../overview/geometry/affine-and-euclidean-geometry/affine-function.md)
- [Characteristic zero](../../../overview/general-algebra/field-theory/characteristic-zero.md)
- [Euclidean affine space](../../../overview/geometry/affine-and-euclidean-geometry/euclidean-affine-space.md)
- [Field $\R$ of real numbers](../../../undergraduate/ring-theory/field-theory/field-r-of-real-numbers.md)
- [Inner product space, over $R$ or $C$](../../../overview/analysis/hilbert-spaces/inner-product-space-over-r-or-c.md)
- [Invertible elements](../../../undergraduate/ring-theory/divisibility-in-integral-domains/invertible-elements.md)

## Sources

- [Mathlib documentation: `EuclideanGeometry.dist_sq_add_dist_sq_add_dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_add_four_mul_dist_sq`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Geometry/Euclidean/EulerQuadrilateral.html#EuclideanGeometry.dist_sq_add_dist_sq_add_dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_add_four_mul_dist_sq)
- [Source of `EuclideanGeometry.dist_sq_add_dist_sq_add_dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_add_four_mul_dist_sq` in Mathlib/Geometry/Euclidean/EulerQuadrilateral.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/Geometry/Euclidean/EulerQuadrilateral.lean#L44)
- [1000+ theorems list: Q18630480](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/1000.yaml#L4188)
- [1000+ theorems project: Q18630480](https://1000-plus.github.io/all.html?length=-1#Q18630480)
- [Wikipedia: Euler's quadrilateral theorem](https://en.wikipedia.org/wiki/Euler's_quadrilateral_theorem)
- [Wikidata: Q18630480](https://www.wikidata.org/wiki/Q18630480)
