---
declaration: theorem
origin: cited
lean: PiatetskiShapiroConjecture.piatetski_shapiro_conjecture, PiatetskiShapiroConjecture.piatetski_shapiro_conjecture.variants.infinitely_many
statement: formalized
---

# The Piatetski-Shapiro Prime Number Conjecture

> For a real exponent $c > 1$, the **Piatetski-Shapiro sequence** is $\mathcal{N}_c = (\lfloor n^c \rfloor)_{n \ge 1}$,
> and a **Piatetski-Shapiro prime** of exponent $c$ is a prime number of the form $\lfloor n^c \rfloor$.
>
> In 1953, Piatetski-Shapiro proved that for $1 < c < \frac{12}{11}$ the prime counting function
>
> $$
>   \pi_c(x) = \#\{1 \le n \le x : \lfloor n^c \rfloor \text{ is prime}\}
> $$
>
> satisfies the asymptotic formula
>
> $$
>   \pi_c(x) \sim \frac{x}{c \log x} \qquad (x \to \infty),
> $$
>
> and it is conjectured that this asymptotic (and in particular the infinitude of Piatetski-Shapiro
> primes) holds for every $1 < c < 2$. Note that $c < 2$ is sharp, since at $c = 2$ we have
> $\lfloor n^2 \rfloor = n^2$, which is never prime.
>
> The admissible range of $c$ has been successively widened, notably to $1 < c < \frac{2817}{2426}$
> by Rivat and Sargos (2001), to $1 < c < \frac{243}{205}$ for infinitely many primes by Rivat and
> Wu (2001), and to $1 < c < 1.1612\dots$ with an asymptotic formula by Guo, Guo, and Lu (2025/2026),
> while the full range $1 < c < 2$ remains open.
>
> *References:*
> - [PS53] I. I. Piatetski-Shapiro, *On the distribution of prime numbers in sequences of the form
>   $[f(n)]$*, Mat. Sb. (N.S.) 33(75) (1953), 559–566.
> - [RS01] J. Rivat and P. Sargos, *Nombres premiers de la forme $\lfloor n^c \rfloor$*, Canad. J.
>   Math. 53 (2001), no. 2, 414–433.
> - [RW01] J. Rivat and J. Wu, *Prime numbers of the form $[n^c]$*, Glasg. Math. J. 43 (2001),
>   no. 2, 237–254.
> - [GGL25] L. Guo, V. Z. Guo, and L. Lu, *The Piatetski-Shapiro prime number theorem*,
>   arXiv:2505.10391.

*Quoted from [FormalConjectures/Paper/PiatetskiShapiroConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PiatetskiShapiroConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 5 test statements and 1 API statement, counted here but not shown.

## `PiatetskiShapiroConjecture.piatetski_shapiro_conjecture`

Open: stated without proof.

> **The Piatetski-Shapiro Prime Number Conjecture** ([PS53]; [GGL25]).
>
> For every real number $c \in (1, 2)$, the Piatetski-Shapiro prime counting function satisfies
>
> $$
>   \pi_c(x) \sim \frac{x}{c \log x} \qquad \text{as } x \to \infty.
> $$

```lean
theorem piatetski_shapiro_conjecture (c : ℝ) (hc1 : 1 < c) (hc2 : c < 2) :
    (fun x : ℝ => (piatetskiShapiroPrimeCounting c x : ℝ)) ~[atTop]
      (fun x : ℝ => x / (c * Real.log x))
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/PiatetskiShapiroConjecture.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PiatetskiShapiroConjecture.lean#L78).

## `PiatetskiShapiroConjecture.piatetski_shapiro_conjecture.variants.infinitely_many`

Open: stated without proof.

> **Infinitude of Piatetski-Shapiro primes** ([PS53]; [GGL25]).
>
> For every real number $c \in (1, 2)$, there are infinitely many positive integers $n$ such that
> $\lfloor n^c \rfloor$ is prime.

```lean
theorem piatetski_shapiro_conjecture.variants.infinitely_many
    (c : ℝ) (hc1 : 1 < c) (hc2 : c < 2) :
    Set.Infinite {n : ℕ | 1 ≤ n ∧ Nat.Prime (piatetskiShapiroSeq c n)}
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/Paper/PiatetskiShapiroConjecture.lean, line 90](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PiatetskiShapiroConjecture.lean#L90).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/PiatetskiShapiroConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/PiatetskiShapiroConjecture.lean)
