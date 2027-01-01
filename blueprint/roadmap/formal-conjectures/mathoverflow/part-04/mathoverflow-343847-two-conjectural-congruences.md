---
declaration: theorem
origin: cited
lean: Mathoverflow343847.mathoverflow_343847, Mathoverflow343847.mathoverflow_343847.variants.fermat_quotient
statement: formalized
---

# Mathoverflow 343847: Two conjectural congruences for Franel numbers

> Zhi-Wei Sun conjectured two congruences modulo $p^3$ for weighted sums of Franel numbers,
> involving Bernoulli numbers and the Fermat quotient of $2$.
>
> *References:*
> - [mathoverflow/343847](https://mathoverflow.net/questions/343847).
> - Asked by [*Zhi-Wei Sun*](https://mathoverflow.net/users/124654/zhi-wei-sun).
> - Zhi-Wei Sun, *Congruences for Franel numbers*, Adv. Appl. Math. 51 (2013), 524–535,
>   [arXiv:1112.1034](https://arxiv.org/abs/1112.1034).

*Quoted from [FormalConjectures/Mathoverflow/343847.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343847.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `Mathoverflow343847.mathoverflow_343847`

Open: stated without proof.

> For every odd prime $p$,
> $\sum_{k=1}^{p-1}\frac{f_{k-1}}{k\,8^{k-1}}\equiv -p^2 B_{p-3}\pmod{p^3}$.

```lean
theorem mathoverflow_343847 :
    ∀ p : ℕ, p.Prime → Odd p →
      CongruentModCube p
        (∑ k ∈ Finset.Ico 1 p, (franel (k - 1) : ℚ) / ((k : ℚ) * 8 ^ (k - 1)))
        (-(p : ℚ) ^ 2 * bernoulli (p - 3))
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/343847.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343847.lean#L54).

## `Mathoverflow343847.mathoverflow_343847.variants.fermat_quotient`

Open: stated without proof.

> For every odd prime $p$,
> $\sum_{k=1}^{p-1}\frac{f_k}{k\,8^k}\equiv
> 3q_p(2)-\frac{3}{2}p\,q_p(2)^2+p^2q_p(2)^3\pmod{p^3}$.

```lean
theorem mathoverflow_343847.variants.fermat_quotient :
    ∀ p : ℕ, p.Prime → Odd p →
      CongruentModCube p
        (∑ k ∈ Finset.Ico 1 p, (franel k : ℚ) / ((k : ℚ) * 8 ^ k))
        (3 * fermatQuotientTwo p - 3 / 2 * p * fermatQuotientTwo p ^ 2 +
          (p : ℚ) ^ 2 * fermatQuotientTwo p ^ 3)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Mathoverflow/343847.lean, line 65](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343847.lean#L65).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/343847.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/343847.lean)
- [mathoverflow/343847](https://mathoverflow.net/questions/343847)
