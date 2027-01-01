---
declaration: theorem
origin: cited
lean: LaverTable.laver_first_row_unbounded
statement: formalized
---

# First-row periods of Laver tables

> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Laver_table)
>
> The $n$-th Laver table is the unique operation $\star$ on $\{1, \ldots, 2^n\}$ with
> $p \star 1 \equiv p + 1 \pmod{2^n}$ and $p \star (q \star r) = (p \star q) \star (p \star r)$.
> Here the element $p$ is represented by $p - 1 \in$ `ZMod (2 ^ n)`, so the element $1$ is `0`.

*Quoted from [FormalConjectures/Wikipedia/LaverTable.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LaverTable.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `LaverTable.laver_first_row_unbounded`

Open: stated without proof.

> Are the periods of the first rows of the Laver tables unbounded? Laver proved this assuming the
> existence of a rank-into-rank cardinal. Wikipedia asks whether ZFC alone proves it.

```lean
theorem laver_first_row_unbounded :
    ∀ M : ℕ, ∃ n, ∀ op, IsLaverTable n op → M ≤ firstRowPeriod n op
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [08 General algebraic systems](../../by-subject/part-01/08-general-algebraic-systems/README.md). Declared in [FormalConjectures/Wikipedia/LaverTable.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LaverTable.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/LaverTable.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/LaverTable.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Laver_table)
