---
declaration: theorem
origin: cited
lean: Mathoverflow519995.recover_diagram
statement: formalized
---

# Recovering a Young diagram from rowmotion orbit polynomials

> *References:*
> - [Tony Lee, MathOverflow 519995](https://mathoverflow.net/questions/519995)

*Quoted from [FormalConjectures/Mathoverflow/519995.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519995.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow519995.recover_diagram`

Open: stated without proof.

> Does the multiset of orbit polynomials determine a diagram up to transposition?

```lean
theorem recover_diagram :
    ∀ D E : YoungDiagram, multiplicity D = multiplicity E → D = E ∨ D = E.transpose
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Mathoverflow/519995.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519995.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/519995.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/519995.lean)
- [Tony Lee, MathOverflow 519995](https://mathoverflow.net/questions/519995)
