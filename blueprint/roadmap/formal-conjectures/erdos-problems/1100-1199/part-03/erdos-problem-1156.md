---
declaration: theorem
origin: cited
lean: Erdos1156.erdos_1156.parts.i, Erdos1156.erdos_1156.parts.ii
statement: formalized
---

# Erdős Problem 1156

> *Reference:* [erdosproblems.com/1156](https://www.erdosproblems.com/1156)
>
> Let $G$ be a random graph on $n$ vertices, in which every edge is included
> independently with probability $1/2$ (the Erdős–Rényi model $G(n, 1/2)$).
>
> Bollobás [Bo88] proved that $\chi(G) \sim n / (2 \log_2 n)$ with high probability.
> Shamir and Spencer [ShSp87] proved concentration bounds. Scott [Sc17] gives a proof of
> Alon’s sharper result: concentration in windows of width $\omega(n)$ whenever
> $\omega(n)\log n/\sqrt{n}\to\infty$.
> Heckel and Riordan [HeRi23] proved non-concentration in intervals of width $n^c$,
> for $c<1/2$, along infinitely many values of $n$.
>
> [AlSp92] Alon, N. and Spencer, J., _The Probabilistic Method_, Wiley, 1992.
>
> [AlSp16] Alon, N. and Spencer, J. H., _The Probabilistic Method_, 4th ed., Wiley, 2016.
>
> [Bo88] Bollobás, B., _The chromatic number of random graphs_. Combinatorica (1988), 49–55.
>
> [He21] Heckel, A., _Non-concentration of the chromatic number of a random graph_.
> J. Amer. Math. Soc. (2021), 245–260.
>
> [HeRi23] Heckel, A. and Riordan, O., _How does the chromatic number of a random graph vary?_
> J. Lond. Math. Soc. (2) (2023), 1769–1815.
>
> [Sc17] Scott, A., _On the concentration of the chromatic number of random graphs_.
> arXiv:0806.0178 (2017).
>
> [ShSp87] Shamir, E. and Spencer, J., _Sharp concentration of the chromatic number on random
> graphs $G_{n,p}$_. Combinatorica (1987), 121–129.
>
> [Va99] Various, *Some of Paul’s favorite problems*. Conference booklet (1999), Problem 3.64.

*Quoted from [FormalConjectures/ErdosProblems/1156.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1156.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1156](https://www.erdosproblems.com/1156).

The file states 2 research or textbook statements: 2 open. It also has 2 API statements, counted here but not shown.

## `Erdos1156.erdos_1156.parts.i`

Open: stated without proof.

> Erdős Problem 1156, Part 1 [AlSp92]:
>
> There exists a constant $C$ such that $\chi(G(n, 1/2))$ is almost surely concentrated
> on at most $C$ values. That is, for every $\varepsilon > 0$ and all sufficiently large $n$,
> there is a set $S$ of at most $C$ natural numbers with
> $\mathbb{P}(\chi(G) \in S) \geq 1 - \varepsilon$.

```lean
theorem erdos_1156.parts.i :
    ∃ C : ℕ, ∀ ε : ℝ, 0 < ε →
      ∀ᶠ n in atTop,
        ∃ S : Finset ℕ, S.card ≤ C ∧
          chromaticNumberProb n (· ∈ S) ≥ 1 - ε
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1156.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1156.lean#L101).

## `Erdos1156.erdos_1156.parts.ii`

Open: stated without proof.

> Erdős Problem 1156, Part 2 [AlSp92] [Va99]:
>
> There exists a function $\omega : \mathbb{N} \to \mathbb{R}$ with $\omega(n) \to \infty$ such that
> for every function $f : \mathbb{N} \to \mathbb{R}$, for all sufficiently large $n$,
>
> $$
> \mathbb{P}(|\chi(G) - f(n)| < \omega(n)) < 1/2.
> $$
>
> That is, the chromatic number cannot be concentrated in any interval of width
> $2\omega(n)$ with probability $\geq 1/2$.

```lean
theorem erdos_1156.parts.ii :
    ∃ ω : ℕ → ℝ, Tendsto ω atTop atTop ∧
      ∀ f : ℕ → ℝ, ∀ᶠ n in atTop,
        chromaticNumberProb n (fun k => |(k : ℝ) - f n| < ω n) < 1 / 2
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/1156.lean, line 120](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1156.lean#L120).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1156.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/1156.lean)
- [erdosproblems.com/1156](https://www.erdosproblems.com/1156)
