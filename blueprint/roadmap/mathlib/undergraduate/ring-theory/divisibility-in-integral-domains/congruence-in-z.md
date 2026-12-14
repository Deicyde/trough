# Congruence in $\Z$

`a ≡ b [ZMOD n]` when `a % n = b % n`.

```lean
Int.ModEq (n a b : ℤ) : Prop
```

## Depends on

- [Integer](../../../overview/general-algebra/numbers/integer.md)

## Sources

- [Mathlib documentation: `Int.ModEq`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Int/ModEq.html#Int.ModEq)
- [Source of `Int.ModEq` in Mathlib/Data/Int/ModEq.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Data/Int/ModEq.lean#L29)
- [Mathlib undergraduate list: Ring Theory › Divisibility in integral domains](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/undergrad.yaml#L152)
