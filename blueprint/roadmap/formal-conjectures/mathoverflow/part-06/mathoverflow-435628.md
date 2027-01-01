---
declaration: theorem
origin: cited
lean: Mathoverflow435628.mathoverflow_435628
statement: formalized
---

# Mathoverflow 435628

> There are infinitely many positive integers $k$ such that the closed interval $[k, k + 99]$
> contains between $2$ and $23$ prime numbers.
>
> This is the conjecture stated in the source and in its title. It does not fix the number of
> primes: by the pigeonhole principle, it is equivalent to the existence of some
> $m \in \{2, \dots, 23\}$ for which infinitely many such intervals contain exactly $m$ primes.
> As the source notes, any single case of Polignac's conjecture for a prime gap of at most $98$
> would imply it.
>
> *References:*
> - [mathoverflow/435628](https://mathoverflow.net/questions/435628), asked by user
>   [*Marco Ripà*](https://mathoverflow.net/users/481829/marco-rip%c3%a0).

*Quoted from [FormalConjectures/Mathoverflow/435628.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/435628.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow435628.mathoverflow_435628`

Open: stated without proof.

> There are infinitely many positive integers $k$ such that $[k, k + 99]$ contains between
> $2$ and $23$ primes.

```lean
theorem mathoverflow_435628 :
    {k : ℕ | 0 < k ∧ 2 ≤ primesInInterval k ∧ primesInInterval k ≤ 23}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/435628.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/435628.lean#L48).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/435628.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/435628.lean)
- [mathoverflow/435628](https://mathoverflow.net/questions/435628)
