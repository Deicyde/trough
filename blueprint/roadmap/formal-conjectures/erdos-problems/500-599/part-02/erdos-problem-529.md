---
declaration: theorem
origin: cited
lean: Erdos529.erdos_529.parts.i, Erdos529.erdos_529.parts.ii
statement: formalized
---

# Erdős Problem 529

> Let $d_k(n)$ denote the expected Euclidean distance from the origin of the endpoint of a
> uniformly random $n$-step self-avoiding walk on $\mathbb{Z}^k$. The problem asks whether
> $d_2(n)/\sqrt{n} \to \infty$ (Part 1) and whether $d_k(n) \ll \sqrt{n}$ for $k \geq 3$ (Part 2).
>
> *Reference:* [erdosproblems.com/529](https://www.erdosproblems.com/529)
>
> [Er61] Erdős, P., _Some unsolved problems_, Magyar Tud. Akad. Mat. Kutató Int. Közl. 6 (1961),
> 221–254, p. 254.
>
> [Sl87] Slade, G., _The diffusion of self-avoiding random walk in high dimensions_,
> Comm. Math. Phys. **108** (1987), 661–683.
>
> [HaSl91] Hara, T., Slade, G., _Critical behaviour of self-avoiding walk in five or more
> dimensions_, Bull. Amer. Math. Soc. (N.S.) **25** (1991), 417–423.
>
> [HaSl92] Hara, T., Slade, G., _Self-avoiding walk in five or more dimensions. I. The critical
> behaviour_, Comm. Math. Phys. **147** (1992), 101–136.
>
> [MaSl93] Madras, N., Slade, G., _The Self-Avoiding Walk_, Birkhäuser (1993), xiv+425 pp.
>
> [DuHa13] Duminil-Copin, H., Hammond, A., _Self-avoiding walk is sub-ballistic_,
> Comm. Math. Phys. **324** (2013), 401–423.

*Quoted from [FormalConjectures/ErdosProblems/529.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/529.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/529](https://www.erdosproblems.com/529).

The file states 2 research or textbook statements: 2 open.

## `Erdos529.erdos_529.parts.i`

Open: stated without proof.

> Erdős Problem 529, Part 1:
>
> Let $d_k(n)$ be the expected distance from the origin after taking $n$ steps of a
> uniformly random self-avoiding walk in $\mathbb{Z}^k$. Is it true that
>
> $$\lim_{n \to \infty} \frac{d_2(n)}{n^{1/2}} = \infty?$$
>
> That is, in two dimensions, does the expected endpoint distance grow strictly
> faster than $\sqrt{n}$?
>
> Duminil-Copin and Hammond [DuHa13] proved $d_2(n) = o(n)$. It is conjectured
> that $d_2(n) \sim D \cdot n^{3/4}$.

```lean
theorem erdos_529.parts.i :
    Tendsto (fun n : ℕ => expectedSAWDist n 2 / (n : ℝ) ^ ((1 : ℝ) / 2))
      atTop atTop
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/529.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/529.lean#L93).

## `Erdos529.erdos_529.parts.ii`

Open: stated without proof.

> Erdős Problem 529, Part 2:
>
> Is it true that $d_k(n) \ll n^{1/2}$ for $k \geq 3$?
>
> Hara and Slade proved $d_k(n) \sim D \cdot n^{1/2}$ for all $k \geq 5$. It is now believed
> that this is false for $k = 3$ and $k = 4$: the conjectured behavior is
> $d_3(n) \sim n^{\nu}$ where $\nu \approx 0.59$ and
> $d_4(n) \sim D \cdot (\log n)^{1/8} \cdot n^{1/2}$.

```lean
theorem erdos_529.parts.ii :
    ∀ k : ℕ, k ≥ 3 →
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ n in atTop,
      expectedSAWDist n k ≤ C * (n : ℝ) ^ ((1 : ℝ) / 2)
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/ErdosProblems/529.lean, line 109](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/529.lean#L109).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/529.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/ErdosProblems/529.lean)
- [erdosproblems.com/529](https://www.erdosproblems.com/529)
