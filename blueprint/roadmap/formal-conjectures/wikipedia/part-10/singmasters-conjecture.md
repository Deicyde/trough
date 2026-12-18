---
declaration: theorem
origin: cited
lean: Singmaster.singmaster
statement: formalized
---

# Singmaster's conjecture

> Singmaster's conjecture says that for any integer $t>1$, the number of solutions to the equation:
>
> $\binom{n}{k} = t,\quad 1 \le k < n,$
>
> with $\binom{n}{k}$ being the numbers that appear in Pascal's triangle, is bounded by a global
> constant $O(1)$.
>
> *Reference:* [Wikipedia](https://en.wikipedia.org/wiki/Singmaster%27s_conjecture)

*Quoted from [FormalConjectures/Wikipedia/Singmaster.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Singmaster.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Singmaster.singmaster`

Open: stated without proof.

> Singmaster's conjecture: the number of times any number $t > 1$ appears in
> Pascal's triangle is bounded.

```lean
theorem singmaster: ∃ (C : ℕ), ∀ (t : ℕ), t > 1 →
    (Singmaster.solutions t).Finite ∧ (Singmaster.solutions t).ncard ≤ C
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/Singmaster.lean, line 49](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Singmaster.lean#L49).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/Singmaster.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Wikipedia/Singmaster.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Singmaster%27s_conjecture)
