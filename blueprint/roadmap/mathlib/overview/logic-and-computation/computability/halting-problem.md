# Halting problem

The **Halting problem** is not computable

```lean
ComputablePred.halting_problem (n : ℕ) : ¬ComputablePred fun c => (c.eval n).Dom
```

## Depends on

- [In terms of general recursive functions](computable-function/in-terms-of-general-recursive-functions.md)

## Proof depends on

- [Rice theorem](rice-theorem.md)

## Sources

- [Mathlib documentation: `ComputablePred.halting_problem`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/Halting.html#ComputablePred.halting_problem)
- [Source of `ComputablePred.halting_problem` in Mathlib/Computability/Halting.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Computability/Halting.lean#L64)
- [Mathlib overview: Logic and computation › Computability](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L608)
