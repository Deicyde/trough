# NFA

An NFA is a set of states \(`σ`\), a transition function from state to state labelled by the
alphabet \(`step`\), a set of starting states \(`start`\) and a set of acceptance states \(`accept`\).
Note the transition function sends a state to a `Set` of states. These are the states that it
may be sent to.

```lean
NFA.{u, v} (α : Type u) (σ : Type v) : Type (max u v)
```

## Depends on

- [Set](../../data-structures/sets/set.md)

## Sources

- [Mathlib documentation: `NFA`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/NFA.html#NFA)
- [Source of `NFA` in Mathlib/Computability/NFA.lean](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/Mathlib/Computability/NFA.lean#L54)
- [Mathlib overview: Logic and computation › Formal languages](https://github.com/leanprover-community/mathlib4/blob/a02548510380d41738abc10f81cc87450990e284/docs/overview.yaml#L617)
