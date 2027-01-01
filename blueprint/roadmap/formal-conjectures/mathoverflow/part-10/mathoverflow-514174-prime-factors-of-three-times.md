---
declaration: theorem
origin: cited
lean: Mathoverflow514174.mathoverflow_514174
statement: formalized
---

# Mathoverflow 514174: Prime factors of three times a power of two minus one modulo eight

> Let $A$ be the set of positive integers $n$ such that every prime factor of $3\cdot 2^n-1$
> is congruent to $1$ or $7$ modulo $8$. The source asks about the size of
> $A(x)=|A\cap[1,x]|$ and, in particular, whether $A$ is infinite.
>
> *References:*
> - [mathoverflow/514174](https://mathoverflow.net/questions/514174).
> - Asked by [*user597181*](https://mathoverflow.net/users/597181/user597181).

*Quoted from [FormalConjectures/Mathoverflow/514174.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514174.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow514174.mathoverflow_514174`

Open: stated without proof.

> Are there infinitely many positive integers $n$ such that every prime factor of
> $3\cdot 2^n-1$ is congruent to $\pm 1$ modulo $8$?

```lean
theorem mathoverflow_514174 : A.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/514174.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514174.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/514174.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/514174.lean)
- [mathoverflow/514174](https://mathoverflow.net/questions/514174)
