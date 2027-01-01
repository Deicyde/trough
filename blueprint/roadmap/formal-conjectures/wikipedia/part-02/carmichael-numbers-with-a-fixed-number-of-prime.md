---
declaration: theorem
origin: cited
lean: CarmichaelPrimeFactors.infinite_carmichael_three_prime_factors, CarmichaelPrimeFactors.infinite_carmichael_card_primeFactors, CarmichaelPrimeFactors.infinite_carmichael_card_primeFactors.variants.exists, CarmichaelPrimeFactors.infinite_carmichael_three_prime_factors.variants.chernick, CarmichaelPrimeFactors.granville_pomerance
statement: formalized
---

# Carmichael numbers with a fixed number of prime factors

> A Carmichael number is a composite $n$ with $a^n \equiv a \pmod n$ for all $a$. Such a number is
> squarefree with at least three prime factors. It is open whether, for a fixed $R \ge 3$, there are
> infinitely many Carmichael numbers with exactly $R$ prime factors. It is not even known that one
> exists for every $R$. Chernick showed that Dickson's conjecture would give an infinite family for
> every $R$. Granville and Pomerance conjectured the order of growth of the count.
>
> *References:*
> - [Wikipedia: Carmichael number](https://en.wikipedia.org/wiki/Carmichael_number)
> - J. Chernick, *On Fermat's simple theorem*, Bull. Amer. Math. Soc. **45** (1939), 269--274,
>   [doi:10.1090/S0002-9904-1939-06953-X](https://doi.org/10.1090/S0002-9904-1939-06953-X)
> - A. Granville and C. Pomerance, *Two contradictory conjectures concerning Carmichael numbers*,
>   Math. Comp. **71** (2002), 883--908,
>   [doi:10.1090/S0025-5718-01-01355-2](https://doi.org/10.1090/S0025-5718-01-01355-2)
> - T. Wright, *Factors of Carmichael numbers and an even weaker $k$-tuples conjecture*,
>   Bull. Aust. Math. Soc. **99** (2019), 376--384,
>   [doi:10.1017/S0004972719000133](https://doi.org/10.1017/S0004972719000133)
> - D. Larsen and T. Wright, *Carmichael numbers with a specified number of prime factors*,
>   [arXiv:2510.16632](https://arxiv.org/abs/2510.16632)
> - W. R. Alford, J. Grantham, S. Hayman and A. Shallue, *Constructing Carmichael numbers through
>   improved subset-product algorithms*, Math. Comp. **83** (2014), 899--915,
>   [arXiv:1203.6664](https://arxiv.org/abs/1203.6664)
> - J. Grantham, A. Shallue and J. Webster, *Constructing large Euler pseudoprimes through
>   Carmichael products*, [arXiv:2611.33446](https://arxiv.org/abs/2611.33446), §5.2

*Quoted from [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 5 open.

## `CarmichaelPrimeFactors.infinite_carmichael_three_prime_factors`

Open: stated without proof.

> There are infinitely many Carmichael numbers with exactly three prime factors.

```lean
theorem infinite_carmichael_three_prime_factors :
    {n : ℕ | IsCarmichael n ∧ n.primeFactors.card = 3}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean#L63).

## `CarmichaelPrimeFactors.infinite_carmichael_card_primeFactors`

Open: stated without proof.

> For every $R \ge 3$ there are infinitely many Carmichael numbers with exactly $R$ prime factors.
>
> Existence is known for all sufficiently large $R$ (Larsen--Wright, Theorem 1). By computation,
> a Carmichael number with exactly $R$ prime factors is known for every
> $3 \le R \le 340{,}210{,}163$ (Grantham--Shallue--Webster, §5.2). This extends the range
> $3 \le R \le 19{,}565{,}220$ of Alford--Grantham--Hayman--Shallue, who also constructed a
> Carmichael number with $10{,}333{,}229{,}505$ prime factors. It remains open whether a Carmichael
> number with exactly $R$ prime factors exists for every $R \ge 3$.

```lean
theorem infinite_carmichael_card_primeFactors (R : ℕ) (hR : 3 ≤ R) :
    {n : ℕ | IsCarmichael n ∧ n.primeFactors.card = R}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean#L78).

## `CarmichaelPrimeFactors.infinite_carmichael_card_primeFactors.variants.exists`

Open: stated without proof.

> For every $R \ge 3$ there is a Carmichael number with exactly $R$ prime factors.

```lean
theorem infinite_carmichael_card_primeFactors.variants.exists (R : ℕ) (hR : 3 ≤ R) :
    ∃ n : ℕ, IsCarmichael n ∧ n.primeFactors.card = R
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean, line 86](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean#L86).

## `CarmichaelPrimeFactors.infinite_carmichael_three_prime_factors.variants.chernick`

Open: stated without proof.

> **Chernick's form.** There are infinitely many $k$ such that $6k+1$, $12k+1$ and $18k+1$ are all
> prime. This is a case of Dickson's conjecture. For such $k$ the product is a Carmichael number
> with three prime factors, so it implies `infinite_carmichael_three_prime_factors`.

```lean
theorem infinite_carmichael_three_prime_factors.variants.chernick :
    {k : ℕ | (6 * k + 1).Prime ∧ (12 * k + 1).Prime ∧ (18 * k + 1).Prime}.Infinite
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean#L96).

## `CarmichaelPrimeFactors.granville_pomerance`

Open: stated without proof.

> **Granville--Pomerance conjecture.** For every $R \ge 3$, the number of Carmichael numbers up to
> $x$ with exactly $R$ prime factors is $x^{1/R + o(1)}$.

```lean
theorem granville_pomerance (R : ℕ) (hR : 3 ≤ R) :
    Tendsto (fun x : ℝ ↦ Real.log (carmichaelCount R x) / Real.log x) atTop (𝓝 (1 / R))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean, line 105](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean#L105).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/CarmichaelPrimeFactors.lean)
- [Wikipedia: Carmichael number](https://en.wikipedia.org/wiki/Carmichael_number)
