---
declaration: theorem
origin: cited
lean: Mathoverflow390459.mathoverflow_390459, Mathoverflow390459.mathoverflow_390459.variants.specific
statement: formalized
---

# Mathoverflow 390459: Positive integers as a quadratic polynomial plus a power of two

> Is there an integer-valued quadratic polynomial $P(x,y)$ in two variables such that
>
> $$\{P(x,y)+2^k : x,y\in\mathbb Z,\ k\in\mathbb N\}=\mathbb Z^+,$$
>
> where $\mathbb N$ includes $0$? A polynomial is integer-valued if it takes integer values at
> all integer pairs. A second question asks whether every positive integer has the specific form
> $x(3x+1)/2+y(7y+1)/2+2^k$.
>
> The value $8558169401$ was reported as a counterexample to the second question, but a later
> comment on the question gives representations of it, for example
> $(x,y,k)=(51199,-36356,1)$.
>
> *References:*
> - [mathoverflow/390459](https://mathoverflow.net/questions/390459).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - [OEIS A343503](https://oeis.org/A343503).

*Quoted from [FormalConjectures/Mathoverflow/390459.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/390459.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow390459.mathoverflow_390459`

Open: stated without proof.

> Is there a quadratic polynomial $P$ in two variables, integer-valued on $\mathbb Z^2$,
> such that the values $P(x,y)+2^k$ are exactly the positive integers?

```lean
theorem mathoverflow_390459 :
    ∃ P : MvPolynomial (Fin 2) ℚ, P.totalDegree = 2 ∧
      (∀ x y : ℤ, ∃ z : ℤ, MvPolynomial.eval ![(x : ℚ), (y : ℚ)] P = z) ∧
      {v : ℚ | ∃ x y : ℤ, ∃ k : ℕ,
        v = MvPolynomial.eval ![(x : ℚ), (y : ℚ)] P + 2 ^ k} =
      {v : ℚ | ∃ n : ℕ, 0 < n ∧ v = n}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/390459.lean, line 46](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/390459.lean#L46).

## `Mathoverflow390459.mathoverflow_390459.variants.specific`

Open: stated without proof.

> Can every positive integer be written as $x(3x+1)/2+y(7y+1)/2+2^k$ with
> $x,y\in\mathbb Z$ and $k\in\mathbb N$?

```lean
theorem mathoverflow_390459.variants.specific :
    ∀ n : ℕ, 0 < n → ∃ x y : ℤ, ∃ k : ℕ,
      (n : ℚ) = (x : ℚ) * (3 * x + 1) / 2 + (y : ℚ) * (7 * y + 1) / 2 + 2 ^ k
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/390459.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/390459.lean#L57).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/390459.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/390459.lean)
- [mathoverflow/390459](https://mathoverflow.net/questions/390459)
