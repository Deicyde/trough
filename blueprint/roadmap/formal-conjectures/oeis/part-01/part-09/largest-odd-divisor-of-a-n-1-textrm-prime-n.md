---
declaration: theorem
origin: cited
lean: OeisA114216.conjecture
statement: formalized
---

# Largest odd divisor of $a(n-1) + \textrm{prime}(n)$

> $a(0)=0$; thereafter $a(n)$ = largest odd divisor of $a(n-1) + \textrm{prime}(n)$.
>
> *References:*
> - [A114216](https://oeis.org/A114216)

*Quoted from [FormalConjectures/OEIS/114216.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/114216.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 6 test statements, counted here but not shown.

## `OeisA114216.conjecture`

Solved: stated here without proof.

> Is $a(33900)$ the last term equal to $1$?
>
> Answer: No. $a(78493252) = 1$: the $78493252$nd prime is $1579691809$ and
> $a(78493251) + 1579691809 = 2^{31}$. This term is listed in
> [A114217](https://oeis.org/A114217) (Donovan Johnson, 2010).

```lean
theorem conjecture :
  ¬ ∀ n > 33900, a n ≠ 1
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/114216.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/114216.lean#L89).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/114216.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/114216.lean)
- [A114216](https://oeis.org/A114216)
