---
declaration: theorem
origin: cited
lean: Mathoverflow515601.mathoverflow_515601
statement: formalized
---

# Mathoverflow 515601: Expressing decimal digit deletion using floor and arithmetic

> Let $d$ delete every digit $7$ from the decimal expansion of a natural number, for example
> $d(2798)=298$ and $d(7)=0$. Let $G$ be the smallest set of functions from the natural numbers to
> the real numbers containing all real constants and the identity, and closed under addition,
> multiplication, negation, taking integer parts, and taking reciprocals of functions that never
> vanish. The question is whether $d$ belongs to $G$.
>
> *References:*
> - [mathoverflow/515601](https://mathoverflow.net/questions/515601).
> - Asked by [*Dattier*](https://mathoverflow.net/users/110301/dattier).

*Quoted from [FormalConjectures/Mathoverflow/515601.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515601.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Mathoverflow515601.mathoverflow_515601`

Open: stated without proof.

> Can the function deleting every decimal digit $7$ be generated from constants and the
> identity by addition, multiplication, negation, floor, and reciprocal of nowhere-zero
> functions?

```lean
theorem mathoverflow_515601 :
    Generated (fun n => (lipogram n : ℝ))
```

Category `research open`; AMS [03 Mathematical logic and foundations](../../by-subject/part-01/03-mathematical-logic-and-foundations/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/515601.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515601.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/515601.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/515601.lean)
- [mathoverflow/515601](https://mathoverflow.net/questions/515601)
