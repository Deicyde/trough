---
declaration: theorem
origin: cited
lean: Mathoverflow332147.mathoverflow_332147, Mathoverflow332147.mathoverflow_332147.variants.quadratic_residue
statement: formalized
---

# Mathoverflow 332147: Primes between $n$ and $2n$ with Legendre symbol conditions

> Zhi-Wei Sun proposed refinements of Bertrand's postulate in which the prime
> $p\in(n,2n)$ satisfies a condition on a Legendre symbol.
>
> *References:*
> - [mathoverflow/332147](https://mathoverflow.net/questions/332147).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).

*Quoted from [FormalConjectures/Mathoverflow/332147.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332147.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow332147.mathoverflow_332147`

Open: stated without proof.

> For every integer $n>6$, there is a prime $p$ with $n\lt p<2n$ and
> $\left(\frac{-n}{p}\right)=-1$. For prime $p$, the Jacobi symbol is the Legendre symbol.

```lean
theorem mathoverflow_332147 :
    ∀ n : ℕ, 6 < n → ∃ p : ℕ, n < p ∧ p < 2 * n ∧ p.Prime ∧
      jacobiSym (-(n : ℤ)) p = -1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/332147.lean, line 39](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332147.lean#L39).

## `Mathoverflow332147.mathoverflow_332147.variants.quadratic_residue`

Open: stated without proof.

> For every integer $n>5$, there is a prime $p$ with $n\lt p<2n$ and
> $\left(\frac{2n}{p}\right)=1$.

```lean
theorem mathoverflow_332147.variants.quadratic_residue :
    ∀ n : ℕ, 5 < n → ∃ p : ℕ, n < p ∧ p < 2 * n ∧ p.Prime ∧
      jacobiSym (2 * (n : ℤ)) p = 1
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/332147.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332147.lean#L47).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/332147.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/332147.lean)
- [mathoverflow/332147](https://mathoverflow.net/questions/332147)
