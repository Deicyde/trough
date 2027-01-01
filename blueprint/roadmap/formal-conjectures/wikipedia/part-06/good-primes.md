---
declaration: theorem
origin: cited
lean: GoodPrime.good_primes_density_zero
statement: formalized
---

# Good primes

> Write $p_n$ for the $n$-th prime number, so that $p_1 = 2$, $p_2 = 3$, $p_3 = 5$, and so on. A
> prime $p_n$ is a **good prime** if its square is larger than the product of the two primes that
> sit the same number of places before and after it in the sequence of primes, for every such
> distance:
>
> $$p_n^2 > p_{n-i} \cdot p_{n+i} \qquad \text{for all } 1 \le i \le n - 1.$$
>
> For example, $5 = p_3$ is a good prime because $5^2 = 25 > 3 \cdot 7 = 21$ and
> $25 > 2 \cdot 11 = 22$.
>
> The first good primes are $5, 11, 17, 29, 37, 41, 53, \dots$ (`OEIS A028388`). Selfridge
> conjectured, and Pomerance proved, that there are infinitely many good primes. Pomerance asked
> whether the good primes have density zero among the primes, and this is still open.
>
> In this file the $n$-th prime is `Nat.nth Nat.Prime`, which is $0$-indexed:
> `Nat.nth Nat.Prime 0 = 2`. So if $p = p_n$ is the $n$-th prime, its index is
> $k = n - 1 = $ `Nat.count Nat.Prime p`, and the condition $1 \le i \le n - 1$ becomes
> $1 \le i \le k$.
>
> *References:*
> - [Wikipedia, Good prime](https://en.wikipedia.org/wiki/Good_prime)
> - [OEIS A028388](https://oeis.org/A028388)
> - [Wolfram MathWorld, Good Prime](https://mathworld.wolfram.com/GoodPrime.html)
> - Pomerance, C. (1979). *The prime number graph*, Math. Comp. 33 (145), 399–408.
> - Guy, R. K. (1994). *Unsolved Problems in Number Theory*, 2nd ed., §A14, Springer.

*Quoted from [FormalConjectures/Wikipedia/GoodPrime.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoodPrime.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 5 test statements, counted here but not shown.

## `GoodPrime.good_primes_density_zero`

Open: stated without proof.

> **Density of the good primes** (Pomerance). Do the good primes have density zero among the primes?
> That is, writing $G(x)$ for the number of good primes up to $x$ and $\pi(x)$ for the number of
> primes up to $x$, does $G(x) / \pi(x) \to 0$ as $x \to \infty$?

```lean
theorem good_primes_density_zero :
    {p : ℕ | IsGoodPrime p}.HasDensity 0 {p : ℕ | p.Prime}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Wikipedia/GoodPrime.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoodPrime.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GoodPrime.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GoodPrime.lean)
- [Wikipedia, Good prime](https://en.wikipedia.org/wiki/Good_prime)
