---
declaration: theorem
origin: cited
lean: Erdos943.erdos_943, Erdos943.erdos_943.variants.upper_bound_seven_eighteenths
statement: formalized
---

# Erdős Problem 943

> *References:*
> - [erdosproblems.com/943](https://www.erdosproblems.com/943)
> - [Er76d] Erdős, P., *Problems and results on number theoretic properties of consecutive integers
>   and related questions*. Proceedings of the Fifth Manitoba Conference on Numerical Mathematics
>   (Univ. Manitoba, Winnipeg, Man., 1975) (1976), 25-44.
>   [PDF](https://users.renyi.hu/~p_erdos/1976-39.pdf)
> - [vR26] van Rijn, R., *Erdős Problem 943 and the Asymptotics of Square-Full Triples*.
>   [Hexagon 2612.02061v1](https://hexagonmath.org/2612.02061v1) (2026).

*Quoted from [FormalConjectures/ErdosProblems/943.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/943.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/943](https://www.erdosproblems.com/943).

The file states 2 research or textbook statements: 2 solved.

## `Erdos943.erdos_943`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000012](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000012).

> Let $A$ be the set of powerful numbers (if $p\mid n$ then $p^2\mid n$). Is it true that
> $1_A\ast 1_A(n)=n^{o(1)}$ for every $n$?
>
> Here $n^{o(1)}$ denotes an upper bound, as in [Er76d, p. 34].
>
> The answer is yes by [vR26, Theorem 1.1]. The Lean proof also accounts for the two possible
> representations involving zero.

```lean
theorem erdos_943 :
    ∃ (o : ℕ → ℝ), o =o[atTop] (1 : ℕ → ℝ) ∧ ∀ᶠ n in atTop, (sumRep {n | Powerful n} n) ≤ (n : ℝ)^(o n)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/943.lean, line 50](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/943.lean#L50).

## `Erdos943.erdos_943.variants.upper_bound_seven_eighteenths`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000064](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000064).

> For every $\varepsilon > 0$, $1_A\ast 1_A(n) \ll n^{7/18+\varepsilon}$.
>
> There are $\ll n^{1/2}$ powerful numbers up to $n$, so $1_A\ast 1_A(n) \ll n^{1/2}$ trivially.

```lean
theorem erdos_943.variants.upper_bound_seven_eighteenths :
    ∀ ε > (0 : ℝ), (fun n : ℕ ↦ (sumRep {n | Powerful n} n : ℝ)) =O[atTop]
      fun n : ℕ ↦ (n : ℝ) ^ ((7 : ℝ) / 18 + ε)
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/943.lean, line 61](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/943.lean#L61).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/943.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/943.lean)
- [erdosproblems.com/943](https://www.erdosproblems.com/943)
