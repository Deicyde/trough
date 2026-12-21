# British flag theorem

**British flag theorem**: for a rectangle `a b c d` and any point `p` \(not necessarily in
the plane of the rectangle\), the sum of the squares of the distances from `p` to the opposite
corners `a` and `c` equals the sum of the squares of the distances from `p` to `b` and `d`.

```lean
EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two.{u_1, u_2}
  {V : Type u_1} {P : Type u_2} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [MetricSpace P]
  [NormedAddTorsor V P] {a b c d : P} (h : midpoint ℝ a c = midpoint ℝ b d)
  (ha : EuclideanGeometry.angle b a d = Real.pi / 2) (p : P) :
  dist p a ^ 2 + dist p c ^ 2 = dist p b ^ 2 + dist p d ^ 2
```

## Depends on

- [Affine function](../../../overview/geometry/affine-and-euclidean-geometry/affine-function.md)
- [Angle](../../../overview/geometry/affine-and-euclidean-geometry/angle.md)
- [Characteristic zero](../../../overview/general-algebra/field-theory/characteristic-zero.md)
- [Euclidean affine space](../../../overview/geometry/affine-and-euclidean-geometry/euclidean-affine-space.md)
- [Invertible elements](../../../undergraduate/ring-theory/divisibility-in-integral-domains/invertible-elements.md)

## Sources

- [Mathlib documentation: `EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Geometry/Euclidean/BritishFlag.html#EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two)
- [Source of `EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two` in Mathlib/Geometry/Euclidean/BritishFlag.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Geometry/Euclidean/BritishFlag.lean#L99)
- [1000+ theorems list: Q4971339](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/1000.yaml#L2972)
- [1000+ theorems project: Q4971339](https://1000-plus.github.io/all.html?length=-1#Q4971339)
- [Wikipedia: British flag theorem](https://en.wikipedia.org/wiki/British_flag_theorem)
- [Wikidata: Q4971339](https://www.wikidata.org/wiki/Q4971339)
