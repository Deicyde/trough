# Congruence in $\Z$

`a ≡ b [ZMOD n]` when `a % n = b % n`.

```lean
Int.ModEq (n a b : ℤ) : Prop
```

## Depends on

- [Integer](../../../overview/general-algebra/numbers/integer.md)

## Sources

- [Mathlib documentation: `Int.ModEq`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Int/ModEq.html#Int.ModEq)
- [Source of `Int.ModEq` in Mathlib/Data/Int/ModEq.lean](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/Mathlib/Data/Int/ModEq.lean#L27)
- [Mathlib undergraduate list: Ring Theory › Divisibility in integral domains](https://github.com/leanprover-community/mathlib4/blob/e5c22707fb09aec4979c1180a35373a7ad3c365a/docs/undergrad.yaml#L152)
