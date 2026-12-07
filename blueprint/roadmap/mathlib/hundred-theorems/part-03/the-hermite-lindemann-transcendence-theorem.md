# The Hermite-Lindemann Transcendence Theorem

Mathlib states this as `Complex.linearIndependent_exp`.

```lean
Complex.linearIndependent_exp.{u_1} {ι : Type u_1} (u : ι → ℂ) (hu : ∀ (i : ι), IsAlgebraic ℚ (u i))
  (u_inj : Function.Injective u) :
  LinearIndependent ↥(integralClosure ℚ ℂ) fun i => Complex.exp (u i)
```

## Depends on

- [Algebraic elements](../../undergraduate/ring-theory/field-theory/algebraic-elements.md)
- [Characteristic zero](../../overview/general-algebra/field-theory/characteristic-zero.md)
- [Complex exponential](../../undergraduate/single-variable-complex-analysis/complex-valued-series/complex-exponential.md)
- [Field $\C$ of complex numbers](../../undergraduate/ring-theory/field-theory/field-c-of-complex-numbers.md)
- [Linear independence](../../undergraduate/linear-algebra/fundamentals/linear-independence.md)

## Proof depends on

- [Field $\Q$ of rational numbers](../../undergraduate/ring-theory/field-theory/field-q-of-rational-numbers.md)
- [Fundamental theorem of algebra](../../overview/analysis/complex-analysis/fundamental-theorem-of-algebra.md)
- [Relationship between the coefficients and the roots of a split polynomial](../../undergraduate/ring-theory/polynomial-rings/relationship-between-the-coefficients-and-the-ro.md)
- [Ring structure $\Z$](../../undergraduate/ring-theory/fundamentals/ring-structure-z.md)
- [The Infinitude of Primes](../part-01/the-infinitude-of-primes.md)
- [The Triangle Inequality](../part-04/the-triangle-inequality.md)

## Sources

- [Mathlib documentation: `Complex.linearIndependent_exp`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Transcendental/Lindemann/Basic.html#Complex.linearIndependent_exp)
- [Source of `Complex.linearIndependent_exp` in Mathlib/NumberTheory/Transcendental/Lindemann/Basic.lean](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/Mathlib/NumberTheory/Transcendental/Lindemann/Basic.lean#L86)
- [Freek Wiedijk's 100 theorems, no. 56](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/100.yaml#L287)
- [1000+ theorems list: Q1572474](https://github.com/leanprover-community/mathlib4/blob/475d1b919b5edd716dfb8217c4495a632616e700/docs/1000.yaml#L1787)
- [1000+ theorems project: Q1572474](https://1000-plus.github.io/all.html?length=-1#Q1572474)
- [Wikipedia: Lindemann–Weierstrass theorem](https://en.wikipedia.org/wiki/Lindemann%E2%80%93Weierstrass_theorem)
- [Wikidata: Q1572474](https://www.wikidata.org/wiki/Q1572474)
