---
declaration: theorem
origin: cited
lean: OeisA108569.conjecture
statement: formalized
proof: formalized
---

# Numbers $n$ such that $\phi(n) = \phi(n + \phi(n))$

> *References:*
> - [A108569](https://oeis.org/A108569)
>
> The conjecture of Farideh Firoozbakht (2005) that all terms except the first are even is false.
> The odd number $5095354107 = 3 \cdot 1033 \cdot 1644193$ is a term of the sequence;
> another odd term is $855110560461$.

*Quoted from [FormalConjectures/OEIS/108569.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/108569.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 8 test statements, counted here but not shown.

## `OeisA108569.conjecture`

Proved here.

> Farideh Firoozbakht conjectured that all terms of A108569 except the first one ($a_0 = 1$) are
> even. This is false: $5095354107$ is an odd term (see `A_5095354107`).

```lean
theorem conjecture : ¬ ∀ n, 0 < n → Even (a n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/108569.lean, line 154](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/108569.lean#L154).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/108569.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/108569.lean)
- [A108569](https://oeis.org/A108569)
