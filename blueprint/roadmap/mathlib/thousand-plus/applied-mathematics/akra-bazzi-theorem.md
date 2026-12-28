# Akra–Bazzi theorem

The **Akra-Bazzi theorem**: `T ∈ O(n^p (1 + ∑_u^n g(u) / u^{p+1}))`

```lean
AkraBazziRecurrence.isBigO_asympBound.{u_1} {α : Type u_1} [Fintype α] {T : ℕ → ℝ} {g : ℝ → ℝ}
  {a b : α → ℝ} {r : α → ℕ → ℕ} [Nonempty α] (R : AkraBazziRecurrence T g a b r) :
  T =O[Filter.atTop] AkraBazziRecurrence.asympBound g a b
```

## Depends on

- [Logarithm](../../overview/analysis/special-functions/logarithm.md)

## Proof depends on

- [Characteristic zero](../../overview/general-algebra/field-theory/characteristic-zero.md)
- [Completeness](../../overview/topology/uniform-notions/completeness.md)
- [Convex subsets](../../undergraduate/affine-and-euclidean-geometry/convexity/convex-subsets.md)
- [Holomorphic functions](../../undergraduate/single-variable-complex-analysis/functions-on-one-complex-variable/holomorphic-functions.md)
- [Leibniz formula (Single Variable Real Analysis)](../../undergraduate/single-variable-real-analysis/differentiability/leibniz-formula.md)
- [Ordered ring](../../overview/general-algebra/rings/ordered-ring.md)
- [The Triangle Inequality](../../hundred-theorems/part-04/the-triangle-inequality.md)

## Sources

- [Mathlib documentation: `AkraBazziRecurrence.isBigO_asympBound`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/AkraBazzi/AkraBazzi.html#AkraBazziRecurrence.isBigO_asympBound)
- [Source of `AkraBazziRecurrence.isBigO_asympBound` in Mathlib/Computability/AkraBazzi/AkraBazzi.lean](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/Mathlib/Computability/AkraBazzi/AkraBazzi.lean#L651)
- [1000+ theorems list: Q420714](https://github.com/leanprover-community/mathlib4/blob/a75e65fc89ab867c3d7046a4b7bf28f7ce57eff9/docs/1000.yaml#L441)
- [1000+ theorems project: Q420714](https://1000-plus.github.io/all.html?length=-1#Q420714)
- [Wikipedia: Akra–Bazzi theorem](https://en.wikipedia.org/wiki/Akra%E2%80%93Bazzi_theorem)
- [Wikidata: Q420714](https://www.wikidata.org/wiki/Q420714)
