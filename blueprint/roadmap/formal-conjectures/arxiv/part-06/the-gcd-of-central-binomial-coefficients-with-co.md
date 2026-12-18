---
declaration: theorem
origin: cited
lean: Arxiv.«2612.11603».largest_prime_power_gt_soule, Arxiv.«2612.11603».gcdCoprimeBand_odd, Arxiv.«2612.11603».gcdCoprimeBand_two_pow_add_two
statement: formalized
---

# The gcd of central binomial coefficients with coprime indices

> For $n \ge 2$ let $p^e$ be the largest prime power not exceeding $n$, and let $b(n) = n - p^e$.
> By a theorem of Granville, $b(n)$ is the least $b$ such that the binomial coefficients $C(n, k)$
> with $b < k < n - b$ have a nontrivial common divisor. The range $b(n) < k < n - b(n)$ is the
> *central band*. Write $B_1(n)$ for the set of $C(n, k)$ with $k$ in the central band and
> $\gcd(n, k) = 1$.
>
> Chung studies $\gcd B_1(n)$. Xiao et al. proved that the gcd over the whole central band is $p$.
> Chung proves that for odd $n$ and for all sufficiently large $n$, the prime divisors of
> $\gcd B_1(n)$ are $p$ and the prime divisors of $n$. The paper leaves three conjectures open, stated
> below.
>
> *Reference:* [arxiv/2612.11603](https://arxiv.org/abs/2612.11603)
> **On the greatest common divisor of central binomial coefficients with coprime lower and upper
> indices**
> by *Chan-Liang Chung*

*Quoted from [FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Arxiv.«2612.11603».largest_prime_power_gt_soule`

Open: stated without proof.

> For every $n \ge 2$ and every prime $q \le n$ other than $p$, the largest power of $q$ not exceeding
> $n$ is greater than $b(n)$. The paper establishes this for all $n \le 4 \cdot 10^{18}$ using a
> prime-gap bound together with a direct computation through $10^8$.

```lean
theorem largest_prime_power_gt_soule (n : ℕ) (hn : 2 ≤ n) (q s : ℕ) (hq : q.Prime) (hs : 1 ≤ s)
    (h₁ : q ^ s ≤ n) (h₂ : n < q ^ (s + 1)) (hqp : q ≠ distinguishedPrime n) :
    soule n < q ^ s
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean#L69).

## `Arxiv.«2612.11603».gcdCoprimeBand_odd`

Open: stated without proof.

> For every odd $n > 2$ that is not a prime power, $\gcd B_1(n) = n \cdot p$.
> The paper checks this for all odd $n \le 20000$.

```lean
theorem gcdCoprimeBand_odd (n : ℕ) (hn : 2 < n) (hodd : Odd n) (hpp : ¬ IsPrimePow n) :
    gcdCoprimeBand n = n * distinguishedPrime n
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean#L79).

## `Arxiv.«2612.11603».gcdCoprimeBand_two_pow_add_two`

Open: stated without proof.

> For $r \equiv 0 \pmod{6}$ with $r > 0$, $\gcd B_1(2^r + 2) = 2^{r + 2} + 8$.

```lean
theorem gcdCoprimeBand_two_pow_add_two (r : ℕ) (hr : 0 < r) (h6 : r % 6 = 0) :
    gcdCoprimeBand (2 ^ r + 2) = 2 ^ (r + 2) + 8
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean#L87).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean)
- [arxiv/2612.11603](https://arxiv.org/abs/2612.11603)
