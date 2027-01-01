---
declaration: theorem
origin: cited
lean: Mathoverflow503916.mathoverflow_503916
statement: formalized
---

# Mathoverflow 503916: Convergence to primes under an arithmetic derivative map

> Let $D(n)$ be the arithmetic derivative, defined by $D(p)=1$ for primes $p$ and the Leibniz
> rule $D(ab)=D(a)b+aD(b)$. For a fixed positive integer $k$, consider
>
> $$f_k(n)=n+k\,(D(n)-1).$$
>
> Every prime is a fixed point. The source observes experimentally that if $n>1$ and
> $\gcd(n,k)=1$, then iterating $f_k$ from $n$ eventually reaches a prime, and asks whether this
> is always the case.
>
> *References:*
> - [mathoverflow/503916](https://mathoverflow.net/questions/503916).
> - [OEIS A003415](https://oeis.org/A003415).
> - Asked by [*Augusto Santi*](https://mathoverflow.net/users/150698/augusto-santi).

*Quoted from [FormalConjectures/Mathoverflow/503916.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503916.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow503916.mathoverflow_503916`

Open: stated without proof.

> For every positive integer $k$ and every integer $n>1$ coprime to $k$, does some iterate
> of $f_k$ starting at $n$ reach a prime?

```lean
theorem mathoverflow_503916 :
    ∀ k n : ℕ, 0 < k → 1 < n → Nat.Coprime n k →
      ∃ t : ℕ, ∃ p : ℕ, p.Prime ∧ (f k)^[t] (n : ℤ) = (p : ℤ)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [37 Dynamical systems and ergodic theory](../../by-subject/part-02/37-dynamical-systems-and-ergodic-theory/README.md). Declared in [FormalConjectures/Mathoverflow/503916.lean, line 51](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503916.lean#L51).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/503916.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/503916.lean)
- [mathoverflow/503916](https://mathoverflow.net/questions/503916)
