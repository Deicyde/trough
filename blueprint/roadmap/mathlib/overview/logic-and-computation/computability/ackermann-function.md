# Ackermann function

The two-argument Ackermann function, defined so that

* `ack 0 n = n + 1`

* `ack (m + 1) 0 = ack m 1`

* `ack (m + 1) (n + 1) = ack m (ack (m + 1) n)`.

This is of interest as both a fast-growing function, and as an example of a recursive function that
isn't primitive recursive.

```lean
ack : ℕ → ℕ → ℕ
```

## Depends on

- [Natural number](../../general-algebra/numbers/natural-number.md)

## Sources

- [Mathlib documentation: `ack`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/Ackermann.html#ack)
- [Source of `ack` in Mathlib/Computability/Ackermann.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Computability/Ackermann.lean#L57)
- [Mathlib overview: Logic and computation › Computability](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L606)
