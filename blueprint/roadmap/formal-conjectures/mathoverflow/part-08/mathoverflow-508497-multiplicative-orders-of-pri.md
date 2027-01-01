---
declaration: theorem
origin: cited
lean: Mathoverflow508497.mathoverflow_508497, Mathoverflow508497.mathoverflow_508497.variants.divisibility
statement: formalized
---

# Mathoverflow 508497: Multiplicative orders of primes modulo differences of their powers

> For primes $p>q$ and a positive integer $n$, consider the multiplicative orders of $p$ and $q$
> modulo $p^n-q^n$. Two conjectures assert a dichotomy: the equality of these orders either holds
> for every positive $n$ or fails for infinitely many $n$; likewise, $n$ either divides the order
> of $p$ for every positive $n$ or fails to divide it for infinitely many $n$.
>
> *References:*
> - [mathoverflow/508497](https://mathoverflow.net/questions/508497).
> - Asked by [*John C*](https://mathoverflow.net/users/577809/john-c).

*Quoted from [FormalConjectures/Mathoverflow/508497.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508497.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow508497.mathoverflow_508497`

Open: stated without proof.

> **Conjecture A.** For any primes $p>q$, either there are infinitely many positive integers
> $n$ such that $\operatorname{ord}_{p^n-q^n}(p)\ne\operatorname{ord}_{p^n-q^n}(q)$, or these
> orders are equal for every positive integer $n$.

```lean
theorem mathoverflow_508497 :
    ∀ p q : ℕ, p.Prime → q.Prime → q < p →
      {n : ℕ | 1 ≤ n ∧
        multOrder p (p ^ n - q ^ n) ≠ multOrder q (p ^ n - q ^ n)}.Infinite ∨
      ∀ n : ℕ, 1 ≤ n →
        multOrder p (p ^ n - q ^ n) = multOrder q (p ^ n - q ^ n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/508497.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508497.lean#L45).

## `Mathoverflow508497.mathoverflow_508497.variants.divisibility`

Open: stated without proof.

> **Conjecture B.** For any primes $p>q$, either there are infinitely many positive integers
> $n$ such that $n$ does not divide $\operatorname{ord}_{p^n-q^n}(p)$, or $n$ divides this order
> for every positive integer $n$.

```lean
theorem mathoverflow_508497.variants.divisibility :
    ∀ p q : ℕ, p.Prime → q.Prime → q < p →
      {n : ℕ | 1 ≤ n ∧ ¬ n ∣ multOrder p (p ^ n - q ^ n)}.Infinite ∨
      ∀ n : ℕ, 1 ≤ n → n ∣ multOrder p (p ^ n - q ^ n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/508497.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508497.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/508497.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/508497.lean)
- [mathoverflow/508497](https://mathoverflow.net/questions/508497)
