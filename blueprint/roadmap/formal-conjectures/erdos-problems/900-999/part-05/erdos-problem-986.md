---
declaration: theorem
origin: cited
lean: Erdos986.erdos_986, Erdos986.erdos_986.variants.log_exponent_five, Erdos986.erdos_986.variants.log_exponent_ge_six
statement: formalized
---

# Erdős Problem 986

> *References:*
> - [erdosproblems.com/986](https://www.erdosproblems.com/986)
> - [ChGr98] Chung, F. and Graham, R., *Erdős on Graphs: His Legacy of Unsolved Problems*.
>   A K Peters, Ltd. (1998).
> - [Br26] Bradač, D., Off-diagonal Ramsey numbers. arXiv:2605.28793 (2026).
> - [Sp77] Spencer, J., Asymptotic lower bounds for Ramsey functions. Discrete Math. (1977), 69-76.
> - [MaVe23] Mattheus, S. and Verstraëte, J., The asymptotics of $r(4,t)$. Ann. of Math. (2024),
>   919-941.
> - [AKS80] Ajtai, M., Komlós, J. and Szemerédi, E., A note on Ramsey numbers. J. Combin. Theory
>   Ser. A 29 (1980), 354-360.
> - [Ki95] Kim, J. H., The Ramsey number $R(3,t)$ has order of magnitude $t^2/\log t$. Random
>   Structures Algorithms 7 (1995), 173-207.
> - [OAI26a] OpenAI, The Sharp Logarithmic Exponent of $r(5,t)$. OpenAI Math Release preprint
>   (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf
> - [OAI26b] OpenAI, Sharp Logarithmic Exponents for Fixed Off-Diagonal Ramsey Numbers. OpenAI Math
>   Release preprint (2026).
>   https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf
> - [Ch26] Chen, K., A note on the logarithmic exponent of Ramsey number $r(4,t)$. arXiv:2610.15293
>   (2026).

*Quoted from [FormalConjectures/ErdosProblems/986.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/986.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/986](https://www.erdosproblems.com/986).

The file states 3 research or textbook statements: 3 solved. It also has 1 test statement, counted here but not shown.

## `Erdos986.erdos_986`

Solved: stated here; a Lean proof is at [https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos986.lean#L92](https://github.com/plby/lean-proofs/blob/8822f7ddef30fadbd92e1c6ab4ed897af356af5e/src/latest/ErdosProblems/Erdos986.lean#L92); a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000119](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000119).

> For any fixed $s\geq 3$,
>
> $$R(s,k) \gg \frac{k^{s-1}}{(\log k)^c}$$
>
> for some constant $c=c(s)>0$.
>
> According to Chung and Graham [ChGr98] this was first conjectured by Erdős in 1947.
>
> Proved by Bradač [Br26], with $c=2s-4$.
>
> The linked GitHub proof (Codex and GPT-5.6 Sol) gives `k ^ (s - 1) / (log k) ^ c = O(R(s, k))`
> for a natural `c > 0`, with the Ramsey number defined through `CliqueFree`/`IndepSetFree`; this
> implies the statement below.

```lean
theorem erdos_986 :
    ∀ (s : ℕ) (hs : 3 ≤ s),
      ∃ (c C : ℝ), 0 < c ∧ 0 < C ∧
        ∀ᶠ (k : ℕ) in atTop,
          (SimpleGraph.classicalRamsey s k : ℝ) ≥
            C * (k : ℝ) ^ (s - 1) / (Real.log k) ^ c
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/986.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/986.lean#L69).

## `Erdos986.erdos_986.variants.log_exponent_five`

Solved: stated here without proof.

> For $s = 5$ the exponent of $\log k$ is sharp: for every $\varepsilon > 0$,
>
> $$R(5,k) \geq \frac{k^4}{(\log k)^{3+\varepsilon}}$$
>
> for all sufficiently large $k$. This matches the upper bound $R(5,k) \ll k^4/(\log k)^3$ of
> Ajtai, Komlós and Szemerédi [AKS80] up to the $\varepsilon$.
>
> Proved by an internal OpenAI model in September 2026 [OAI26a]; OpenAI's Lean proof also gives
> the upper bound.

```lean
theorem erdos_986.variants.log_exponent_five :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ (k : ℕ) in atTop,
      (k : ℝ) ^ 4 / (Real.log k) ^ (3 + ε) ≤ SimpleGraph.classicalRamsey 5 k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/986.lean, line 87](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/986.lean#L87).

## `Erdos986.erdos_986.variants.log_exponent_ge_six`

Solved: stated here without proof.

> For every fixed $s \geq 6$ the exponent of $\log k$ is sharp: for every $\varepsilon > 0$,
>
> $$R(s,k) \geq \frac{k^{s-1}}{(\log k)^{s-2+\varepsilon}}$$
>
> for all sufficiently large $k$. This matches the upper bound
> $R(s,k) \ll k^{s-1}/(\log k)^{s-2}$ of Ajtai, Komlós and Szemerédi [AKS80] up to the
> $\varepsilon$.
>
> Proved by an internal OpenAI model in September 2026 [OAI26b]; OpenAI's Lean proof also gives
> the upper bound. For $s = 3$ the order of magnitude $R(3,k) \asymp k^2/\log k$ is due to Kim
> [Ki95]. For $s = 4$, Mattheus and Verstraëte determined $R(4,k)$ up to a factor of order
> $\log^2 k$ [MaVe23]; Chen [Ch26] observes that the bounds for $s \geq 5$, together with the
> proof of the Ajtai–Erdős–Komlós–Szemerédi conjecture, give $R(4,k) = k^3/(\log k)^{2+o(1)}$.

```lean
theorem erdos_986.variants.log_exponent_ge_six :
    ∀ s : ℕ, 6 ≤ s → ∀ ε : ℝ, 0 < ε → ∀ᶠ (k : ℕ) in atTop,
      (k : ℝ) ^ (s - 1) / (Real.log k) ^ ((s : ℝ) - 2 + ε) ≤ SimpleGraph.classicalRamsey s k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/986.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/986.lean#L106).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/986.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/986.lean)
- [erdosproblems.com/986](https://www.erdosproblems.com/986)
