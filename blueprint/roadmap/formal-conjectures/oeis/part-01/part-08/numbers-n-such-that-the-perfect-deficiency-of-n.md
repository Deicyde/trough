---
declaration: theorem
origin: cited
lean: OeisA108864.conjecture
statement: formalized
---

# Numbers $n$ such that the perfect deficiency of $n$ is $\le 10$.

> The perfect deficiency of $n$ (A109883) is the remainder after greedily subtracting
> from $n$ its divisors in increasing order, skipping any divisor larger than the
> current remainder.
>
> *References:*
> - [A108864](https://oeis.org/A108864)
> - [A109883](https://oeis.org/A109883)

*Quoted from [FormalConjectures/OEIS/108864.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/108864.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 solved. It also has 5 test statements, counted here but not shown.

## `OeisA108864.conjecture`

Solved: stated here; a Lean proof is at [https://github.com/Lxsoftroxs/formal-conjectures/blob/b9b84c2b680c2bbaf0af35c69a0f9e4c59646645/FormalConjectures/OEIS/108864.proof.lean#L87-L94](https://github.com/Lxsoftroxs/formal-conjectures/blob/b9b84c2b680c2bbaf0af35c69a0f9e4c59646645/FormalConjectures/OEIS/108864.proof.lean#L87-L94).

> Is $1155$ the last odd number in this sequence?
> ($1155$ is the $59$th term starting from $1$, corresponding to $a(58) = 1155$).
>
> Answer: No. $815634435 = 3 \cdot 5 \cdot 7 \cdot 11 \cdot 547 \cdot 1291$ satisfies
> $\sigma(n) = 2n - 6$; the greedy procedure subtracts all of its proper divisors and leaves
> $6$, so it is an odd term after $1155$ (cf. [A141548](https://oeis.org/A141548)).

```lean
theorem conjecture :
    ¬ ∀ n > 58, Even (a n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/OEIS/108864.lean, line 112](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/108864.lean#L112).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/OEIS/108864.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/OEIS/108864.lean)
- [A108864](https://oeis.org/A108864)
