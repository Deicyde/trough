---
declaration: theorem
origin: cited
lean: OeisA402360.bell_minimum
statement: formalized
---

# Least integers with a prescribed number of unordered squarefree factorizations

> *References:*
> - [A402360](https://oeis.org/A402360)

*Quoted from [FormalConjectures/OEIS/402360.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/402360.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements and 1 API statement, counted here but not shown.

## `OeisA402360.bell_minimum`

Open: stated without proof.

> "Conjecture: a(A000110(r)) = A002110(r) for r >= 2."
>
> The right side is positive, so equality also requires a nonempty preimage.

```lean
theorem bell_minimum (r : ℕ) (hr : 2 ≤ r) :
    a (Nat.bell r) = ∏ i ∈ Finset.range r, Nat.nth Nat.Prime i
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/402360.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/402360.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/402360.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/OEIS/402360.lean)
- [A402360](https://oeis.org/A402360)
