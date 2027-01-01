---
declaration: theorem
origin: cited
lean: Mathoverflow497324.mathoverflow_497324
statement: formalized
---

# Mathoverflow 497324

> There are infinitely many primes $q$ such that
>
> $$\gcd(\operatorname{ord}_q(2),\operatorname{ord}_q(3))=1,$$
>
> where $\operatorname{ord}_q(a)$ is the multiplicative order of $a$ modulo $q$.
> We restrict to primes $q>3$, for which both $2$ and $3$ are nonzero modulo $q$; this does not
> affect the infinitude.
>
> *References:*
> - [mathoverflow/497324](https://mathoverflow.net/questions/497324), asked by user
>   [*mathematician123*](https://mathoverflow.net/users/558153/mathematician123).
> - [A344202](https://oeis.org/A344202)

*Quoted from [FormalConjectures/Mathoverflow/497324.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/497324.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow497324.mathoverflow_497324`

Open: stated without proof.

> There are infinitely many primes $q>3$ such that the multiplicative orders of $2$ and $3$
> modulo $q$ are coprime.

```lean
theorem mathoverflow_497324 :
    {q : ℕ | q.Prime ∧ 3 < q ∧
      Nat.Coprime (orderOf (2 : ZMod q)) (orderOf (3 : ZMod q))}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/497324.lean, line 42](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/497324.lean#L42).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/497324.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/497324.lean)
- [mathoverflow/497324](https://mathoverflow.net/questions/497324)
