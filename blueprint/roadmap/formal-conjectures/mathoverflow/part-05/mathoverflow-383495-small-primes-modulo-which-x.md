---
declaration: theorem
origin: cited
lean: Mathoverflow383495.mathoverflow_383495
statement: formalized
---

# Mathoverflow 383495: Small primes modulo which $x^n-x-1$ is irreducible

> Selmer proved in 1956 that $x^n-x-1$ is irreducible over $\mathbb Q$ for every integer $n>1$.
> Zhi-Wei Sun asked whether, for every such $n$, there is a prime $p\lt n(n+3)/2$ modulo which
> $x^n-x-1$ is irreducible. For $n=20$, the least such prime is $229$, while $20\cdot 23/2=230$.
>
> *References:*
> - [mathoverflow/383495](https://mathoverflow.net/questions/383495).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A223934](https://oeis.org/A223934).
> - [Se56] E. S. Selmer, *On the irreducibility of certain trinomials*, Math. Scand. 4 (1956),
>   287–302.

*Quoted from [FormalConjectures/Mathoverflow/383495.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383495.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow383495.mathoverflow_383495`

Open: stated without proof.

> For every integer $n>1$, is there a prime $p\lt n(n+3)/2$ such that $x^n-x-1$ is
> irreducible modulo $p$?

```lean
theorem mathoverflow_383495 :
    ∀ n : ℕ, 1 < n → ∃ p : ℕ, p.Prime ∧ 2 * p < n * (n + 3) ∧
      Irreducible (X ^ n - X - 1 : Polynomial (ZMod p))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Mathoverflow/383495.lean, line 44](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383495.lean#L44).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/383495.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/383495.lean)
- [mathoverflow/383495](https://mathoverflow.net/questions/383495)
