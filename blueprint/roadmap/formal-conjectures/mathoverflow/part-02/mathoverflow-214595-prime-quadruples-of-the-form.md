---
declaration: theorem
origin: cited
lean: Mathoverflow214595.mathoverflow_214595
statement: formalized
---

# Mathoverflow 214595: Prime quadruples of the form $10^{2^r}+\{1,3,7,9\}$

> For $r=0$ and $r=1$, the four integers $10^{2^r}+1$, $10^{2^r}+3$, $10^{2^r}+7$ and
> $10^{2^r}+9$ are all prime. This file asks whether there are infinitely many such exponents.
>
> *References:*
> - [mathoverflow/214595](https://mathoverflow.net/questions/214595).
> - Asked by [*Denis Serre*](https://mathoverflow.net/users/8799/denis-serre).

*Quoted from [FormalConjectures/Mathoverflow/214595.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/214595.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow214595.mathoverflow_214595`

Open: stated without proof.

> Are there infinitely many $r \ge 0$ such that $10^{2^r}+1$, $10^{2^r}+3$,
> $10^{2^r}+7$ and $10^{2^r}+9$ are all prime?

```lean
theorem mathoverflow_214595 :
    {r : ℕ | ∀ k ∈ ({1, 3, 7, 9} : Finset ℕ), (10 ^ (2 ^ r) + k).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/214595.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/214595.lean#L39).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/214595.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/214595.lean)
- [mathoverflow/214595](https://mathoverflow.net/questions/214595)
