# Polynomial-time computation

A Turing machine + a polynomial time function +
a proof it outputs `f` in at most `time(input.length)` steps.

```lean
Turing.TM2ComputableInPolyTime {α β αΓ βΓ : Type} (ea : α → List αΓ) (eb : β → List βΓ)
  (f : α → β) : Type 1
```

## Depends on

- [Polynomial functions](../../../undergraduate/single-variable-real-analysis/elementary-functions-trigonometric-rational-exp/polynomial-functions.md)

## Sources

- [Mathlib documentation: `Turing.TM2ComputableInPolyTime`](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Computability/TuringMachine/Computable.html#Turing.TM2ComputableInPolyTime)
- [Source of `Turing.TM2ComputableInPolyTime` in Mathlib/Computability/TuringMachine/Computable.lean](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/Mathlib/Computability/TuringMachine/Computable.lean#L169)
- [Mathlib overview: Logic and computation › Complexity](https://github.com/leanprover-community/mathlib4/blob/b77e4ef1570993e0b0c8bc181b609e31269377a4/docs/overview.yaml#L612)
