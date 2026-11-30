# Rational functions

Evaluate a rational function `p` given a ring hom `f` from the scalar field
to the target and a value `x` for the variable in the target.

Fractions are reduced by clearing common denominators before evaluating:
`eval id 1 ((X^2 - 1) / (X - 1)) = eval id 1 (X + 1) = 2`, not `0 / 0 = 0`.

```lean
RatFunc.eval.{u_1, u_2} {K : Type u_1} {L : Type u_2} [Field K] [Field L] (f : K →+* L) (a : L)
  (p : RatFunc K) : L
```

## Depends on

- [Field](../../../overview/general-algebra/field-theory/field.md)
- [Greatest common divisor](../../../overview/general-algebra/divisibility-in-integral-domains/greatest-common-divisor.md)
- [Least common multiple](../../../overview/general-algebra/divisibility-in-integral-domains/least-common-multiple.md)
- [Linear map](../../../overview/linear-algebra/fundamentals/linear-map.md)
- [Rational fraction fields with one indeterminate over a field](../../ring-theory/field-theory/rational-fraction-fields-with-one-indeterminate.md)
- [Rational number](../../../overview/general-algebra/numbers/rational-number.md)

## Sources

- [Mathlib documentation: `RatFunc.eval`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/FieldTheory/RatFunc/AsPolynomial.html#RatFunc.eval)
- [Source of `RatFunc.eval` in Mathlib/FieldTheory/RatFunc/AsPolynomial.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/FieldTheory/RatFunc/AsPolynomial.lean#L138)
- [Mathlib undergraduate list: Single Variable Real Analysis › Elementary functions (trigonometric, rational, $\exp$, $\log$, etc)](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/undergrad.yaml#L331)
