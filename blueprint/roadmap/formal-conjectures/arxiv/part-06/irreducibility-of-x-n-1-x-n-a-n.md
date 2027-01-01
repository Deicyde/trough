---
declaration: theorem
origin: cited
lean: Arxiv.«2510.00020».irreducible_K
statement: formalized
---

# Irreducibility of $x^n + (1 - x)^n + a^n$

> For odd $n > 1$, the polynomial $K_{a,n}(x) = x^n + (1 - x)^n + a^n$ has a rational root for some
> rational $a \notin \{0, -1\}$ if and only if Fermat's Last Theorem fails for exponent $n$.
> Karapetyan conjectures the stronger statement that these polynomials are irreducible over
> $\mathbb{Q}$.
>
> Karapetyan's original conjecture is stated without a parity condition on $n$, but it fails for even
> $n$: for $n = 4$ and $a = 1$ one has $K_{1,4}(x) = 2 (x^2 - x + 1)^2$. In a follow-up paper,
> Karapetyan and Hambardzumyan ask the revised yes-or-no Question 1.2: is $K_{a,n}$ irreducible over
> $\mathbb{Q}$ for every $n > 1$ and every rational $a \notin \{0, 1, -1\}$? The excluded value
> $a = 1$ is the one for which the quartic above is reducible. For odd $n$, $K_{1,n}$ equals $S_n(-x)$
> in the notation of the follow-up, and Nanninga proved that it is irreducible for odd $n \ge 3$. This
> file formalizes the revised question.
>
> *Reference:* [arxiv/2503.22421](https://arxiv.org/abs/2503.22421)
> **On a property of the polynomials $x^n + (1-x)^n + a^n$**
> by *Hayk Karapetyan*
>
> *Follow-up:* [arxiv/2510.00020](https://arxiv.org/abs/2510.00020), Question 1.2
> by *Hayk Karapetyan and Ruben Hambardzumyan*

*Quoted from [FormalConjectures/Arxiv/2510.00020/FermatPolynomialsIrreducible.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.00020/FermatPolynomialsIrreducible.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2510.00020».irreducible_K`

Open: stated without proof.

> **Question 1.2** of Karapetyan and Hambardzumyan: is $x^n + (1 - x)^n + a^n$ irreducible
> over $\mathbb{Q}$ for every $n > 1$ and every rational $a \notin \{0, 1, -1\}$? A negative answer
> would negate the whole universal statement.

```lean
theorem irreducible_K :
    ∀ (a : ℚ), a ≠ 0 → a ≠ 1 → a ≠ -1 → ∀ n : ℕ, 1 < n → Irreducible (K a n)
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [12 Field theory and polynomials](../../by-subject/part-01/12-field-theory-and-polynomials/README.md). Declared in [FormalConjectures/Arxiv/2510.00020/FermatPolynomialsIrreducible.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.00020/FermatPolynomialsIrreducible.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2510.00020/FermatPolynomialsIrreducible.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2510.00020/FermatPolynomialsIrreducible.lean)
- [arxiv/2503.22421](https://arxiv.org/abs/2503.22421)
