---
declaration: theorem
origin: cited
lean: Erdos15.erdos_15, Erdos15.erdos_15.variants.prime_gaps, Erdos15.erdos_15.variants.weighted_prime_gaps
statement: formalized
---

# Erdős Problem 15: Convergence of Series with Primes

> *References:*
> - [erdosproblems.com/15](https://www.erdosproblems.com/15)
> - [Er98] Erdős, Paul, *Some of my new and almost new problems and results in combinatorial
>   number theory*. Number theory (Eger, 1996) (1998), 169–180.

*Quoted from [FormalConjectures/ErdosProblems/15.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/15.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/15](https://www.erdosproblems.com/15).

The file states 3 research or textbook statements: 3 open.

## `Erdos15.erdos_15`

Open: stated without proof.

> Is it true that $\sum_{n=1}^\infty(-1)^n\frac{n}{p_n}$ converges,
> where $p_n$ is the sequence of primes?
>
> Note: In the problem statement, $p_n$ is the $n$-th prime, indexed such that $p_1=2, p_2=3, \ldots$.
> We 0-index here to reflect how Nat.nth works.
>
> Note: convergence here is convergence of the sequence of partial sums, which is what the
> problem asks about. `Summable` would be the wrong notion: it is unconditional summability,
> equivalent over $\mathbb{R}$ to absolute convergence, and $\sum_n n/p_n$ diverges.

```lean
theorem erdos_15 :
    ∃ l : ℝ, Tendsto (fun N => ∑ k ∈ Finset.range N,
      (-1 : ℝ) ^ (k + 1) * (k + 1) / (k.nth Nat.Prime)) atTop (𝓝 l)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/15.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/15.lean#L47).

## `Erdos15.erdos_15.variants.prime_gaps`

Open: stated without proof.

> Erdős [Er98] conjectured that
>
> $$\sum_{n=1}^\infty \frac{(-1)^n}{n(p_{n+1}-p_n)}$$
>
> converges. With $n=k+1$, the gap $p_{n+1}-p_n$ is given by `primeGap k`.

```lean
theorem erdos_15.variants.prime_gaps :
    ∃ l : ℝ, Tendsto (fun N ↦ ∑ k ∈ Finset.range N,
      (-1 : ℝ) ^ (k + 1) / ((k + 1 : ℝ) * primeGap k)) atTop (𝓝 l)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/15.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/15.lean#L58).

## `Erdos15.erdos_15.variants.weighted_prime_gaps`

Open: stated without proof.

> Erdős [Er98] also conjectured that for every $c>0$ the series
>
> $$\sum_{n=3}^\infty \frac{(-1)^n}{n(p_{n+1}-p_n)(\log\log n)^c}$$
>
> converges. We start at $n=3$ so that $\log\log n$ is positive.

```lean
theorem erdos_15.variants.weighted_prime_gaps :
    ∀ c > (0 : ℝ), ∃ l : ℝ, Tendsto (fun N ↦ ∑ k ∈ Finset.range N,
      (-1 : ℝ) ^ (k + 3) / ((k + 3 : ℝ) * primeGap (k + 2) *
        Real.log (Real.log (k + 3)) ^ c)) atTop (𝓝 l)
```

Category `research open`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/15.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/15.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/15.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/15.lean)
- [erdosproblems.com/15](https://www.erdosproblems.com/15)
