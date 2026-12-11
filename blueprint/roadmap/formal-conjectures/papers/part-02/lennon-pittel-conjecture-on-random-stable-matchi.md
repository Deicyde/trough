---
declaration: theorem
origin: cited
lean: LennonPittel.lennon_pittel_conjecture, LennonPittel.fixed_threshold_lower_tail
statement: formalized
---

# Lennon–Pittel conjecture on random stable matchings

> *References:*
> - [On the Likely Number of Stable Marriages](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1194991095&disposition=inline)
>   by *Craig Lennon*, PhD dissertation, The Ohio State University (2007).
> - [On the Likely Number of Solutions for the Stable Marriage Problem](https://doi.org/10.1017/S0963548308009607)
>   by *Craig Lennon and Boris Pittel*, *Combinatorics, Probability and Computing* 18 (2009),
>   371–421.
> - B. Cowgill, *The Lennon–Pittel conjecture on random stable matchings*.
>   [Lean proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-07-000001&version=3).
>
> Let $S_n$ be the number of stable matchings under uniformly random complete strict preferences.

*Quoted from [FormalConjectures/Paper/LennonPittelStableMatchings.lean](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LennonPittelStableMatchings.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [2fead132](https://github.com/google-deepmind/formal-conjectures/tree/2fead132e257716d07f4f62b78946682f05eaa25), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 solved. It also has 1 test statement, counted here but not shown.

## `LennonPittel.lennon_pittel_conjecture`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-07-000001&version=3](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-07-000001&version=3).

> The [Lennon–Pittel conjecture](https://doi.org/10.1017/S0963548308009607) states that for every
> positive nonincreasing sequence $\varepsilon_n \to 0$, the probability that the number $S_n$ of
> stable matchings is at least $\varepsilon_n \mathbb{E}[S_n]$ tends to one.
> Bo Cowgill proved this conjecture in Lean.

```lean
theorem lennon_pittel_conjecture
    (ε : ℕ → ℝ) (hε_pos : ∀ n, 0 < ε n) (hε_antitone : Antitone ε)
    (hε_tendsto : Tendsto ε atTop (𝓝 0)) :
    Tendsto
      (fun n ↦
        (StableMarriage.uniformProfile n).toMeasure
          {p | (StableMarriage.numStableMatchings p : ℝ) ≥
            ε n * StableMarriage.expectedNumStableMatchings n})
      atTop (𝓝 1)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Paper/LennonPittelStableMatchings.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LennonPittelStableMatchings.lean#L57).

## `LennonPittel.fixed_threshold_lower_tail`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000048&version=2](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-27-000048&version=2).

> Cowgill and Cook give a quantitative lower-tail bound for the number $S_n$ of stable
> matchings. There are absolute constants $C,t_0>0$ such that for each fixed $0\lt t\lt t_0$,
> the limit superior of $\Pr(S_n \le t n \log n)$ is at most $C t^2 \log(e/t)$.

```lean
theorem fixed_threshold_lower_tail :
    ∃ C t₀ : ℝ, 0 < C ∧ 0 < t₀ ∧ ∀ t : ℝ, 0 < t → t < t₀ →
      limsup (fun n : ℕ ↦ ((StableMarriage.uniformProfile n).toMeasure
        {p | (StableMarriage.numStableMatchings p : ℝ) ≤
          t * ((n : ℝ) * Real.log n)}).toReal) atTop ≤ C * t ^ 2 * Real.log (Real.exp 1 / t)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Paper/LennonPittelStableMatchings.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LennonPittelStableMatchings.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/LennonPittelStableMatchings.lean at 2fead132](https://github.com/google-deepmind/formal-conjectures/blob/2fead132e257716d07f4f62b78946682f05eaa25/FormalConjectures/Paper/LennonPittelStableMatchings.lean)
- [On the Likely Number of Stable Marriages](https://etd.ohiolink.edu/acprod/odb_etd/ws/send_file/send?accession=osu1194991095&disposition=inline)
