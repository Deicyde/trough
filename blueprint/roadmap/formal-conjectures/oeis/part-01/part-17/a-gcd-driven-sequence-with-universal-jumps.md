---
declaration: theorem
origin: cited
lean: OeisA260194.conjecture
statement: formalized
---

# A GCD-Driven Sequence with Universal Jumps

> OEIS A260194 begins with three ones and then adds the greatest common divisor of the current term
> and the term two places earlier. The open question asks whether every positive integer occurs as
> an adjacent difference.
>
> *References:*
> - [OEIS A260194](https://oeis.org/A260194)
> - [Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000063&version=1)

*Quoted from [FormalConjectures/OEIS/260194.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/260194.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 10 test statements, counted here but not shown.

## `OeisA260194.conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000063&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000063&version=1).

> "Does every positive integer occur as a difference in this sequence?"
>
> The answer is no. The positive integer $14$ never occurs as an adjacent difference.
> The Lean proof uses a finite modular invariant. It was generated using OpenAI ChatGPT/Codex
> under Colton Hines's direction and mechanically verified by Palomar.

```lean
theorem conjecture :
    ¬ (∀ d > 0, ∃ n, a (n + 1) = a n + d)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/260194.lean, line 85](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/260194.lean#L85).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/260194.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/260194.lean)
- [OEIS A260194](https://oeis.org/A260194)
