---
declaration: theorem
origin: cited
lean: Erdos727.erdos_727, Erdos727.erdos_727.variants.k_2, Erdos727.erdos_727.variants.k_1, Erdos727.erdos_727.variants.k_1_2
statement: formalized
---

# Erdős Problem 727

> *References:*
> - [erdosproblems.com/727](https://www.erdosproblems.com/727)
> - [Lan26] Johan Land, *A carry-counting approach to the k = 3 case of Erdős Problem 727* (2026).
>   https://github.com/beetree/math_erdos_727/tree/2c0f2bbbbba46f82011a232233bd0c852c197439
> - [Dai26] Tianyue Dai, *On the factorial divisibility problem of Erdős, Graham, Ruzsa and Straus*
>   (2026). https://github.com/Timony2008/erdos-727/tree/a5c2dfbca4469cabffe22538d72760ff7800abdf
> - [Ban26] Rahil Banthia, *Runs of central binomial coefficients with the same prime divisors*
>   (2026). https://github.com/anotb/central-binomial-runs/releases/tag/v1.0.0

*Quoted from [FormalConjectures/ErdosProblems/727.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/727.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/727](https://www.erdosproblems.com/727).

The file states 4 research or textbook statements: 4 solved.

## `Erdos727.erdos_727`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000124&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000124&version=1).

> Let $k ≥ 2$. Does $((n+k)!)^2∣(2n)!$ hold for infinitely many $n$?
>
> Tianyue Dai [Dai26] proved this for every $k ≥ 2$. Rahil Banthia [Ban26] showed that
> the set of such $n$ has positive lower density in every arithmetic progression.

```lean
theorem erdos_727 : ∀ k ≥ 2,
    Set.Infinite {n : ℕ | (Nat.factorial (n + k)) ^ 2 ∣ Nat.factorial (2 * n)}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/727.lean, line 47](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/727.lean#L47).

## `Erdos727.erdos_727.variants.k_2`

Proved here.

> Let $k = 2$. Does $((n+k)!)^2∣(2n)!$ hold for infinitely many n?
>
> Johan Land [Lan26] proved the case $k = 3$, which also implies this case.

```lean
theorem erdos_727.variants.k_2 :
    letI k := 2
    Set.Infinite {n : ℕ | (Nat.factorial (n + k)) ^ 2 ∣ Nat.factorial (2 * n)}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/727.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/727.lean#L57).

## `Erdos727.erdos_727.variants.k_1`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000040&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000040&version=1).

> Balakran proved this holds for $k = 1$.
>
> Let $k = 1$. Does $((n+k)!)^2∣(2n)!$ for infinitely many $n$?

```lean
theorem erdos_727.variants.k_1 :
    letI k := 1
    Set.Infinite {n : ℕ | (n + k)! ^ 2 ∣ (2 * n)!}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/727.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/727.lean#L70).

## `Erdos727.erdos_727.variants.k_1_2`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000040&version=1](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000040&version=1).

> Erdős, Graham, Ruzsa, and Straus observe that the method of Balakran can be further used to prove
> that there are infinitely many $n$ such that $(n+k)!(n+1)!∣(2n)!$

```lean
theorem erdos_727.variants.k_1_2 (k : ℕ) (hk : 2 ≤ k) :
    Set.Infinite {n : ℕ |
      (Nat.factorial (n + k)) * (Nat.factorial (n + 1)) ∣ Nat.factorial (2 * n)}
```

Category `research solved`; AMS [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/727.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/727.lean#L82).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/727.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/727.lean)
- [erdosproblems.com/727](https://www.erdosproblems.com/727)
