---
declaration: theorem
origin: cited
lean: Erdos576.erdos_576, Erdos576.erdos_576.variants.three_dimensional, Erdos576.erdos_576.variants.lower_bound, Erdos576.erdos_576.variants.upper_bound, Erdos576.erdos_576.variants.missing_edge, Erdos576.erdos_576.variants.sudakov_tomon, Erdos576.erdos_576.variants.janzer_sudakov
statement: formalized
---

# Erdős Problem 576

> *References:*
> - [erdosproblems.com/576](https://www.erdosproblems.com/576)
> - [Er74c] Erdős, Paul, *Extremal problems on graphs and hypergraphs*. (1974), 75-84.
> - [Er81] Erdős, P., *On the combinatorial problems which I would most like to see solved*.
>   Combinatorica (1981), 25-42.
> - [Er93] Erdős, Paul, *Some of my favorite solved and unsolved problems in graph theory*.
>   Quaestiones Math. (1993), 333-350.
> - [ErSi70] Erdős, P. and Simonovits, M., *Some extremal problems in graph theory*.
>   Combinatorial theory and its applications, I-III (1970), 377-390.
> - [SuTo22] Sudakov, Benny and Tomon, István, *The extremal number of tight cycles*.
>   Int. Math. Res. Not. IMRN (2022), 9663-9684.
> - [JaSu22] Janzer, O. and Sudakov, B., *On the Turán number of the hypercube*.
>   arXiv:2211.02015 (2024).

*Quoted from [FormalConjectures/ErdosProblems/576.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/576](https://www.erdosproblems.com/576).

The file states 7 research or textbook statements: 2 open and 5 solved.

## `Erdos576.erdos_576`

Open: stated without proof.

> Let $Q_k$ be the $k$-dimensional hypercube graph (so that $Q_k$ has $2^k$ vertices and
> $k2^{k-1}$ edges). Determine the behaviour of
>
> $$\mathrm{ex}(n;Q_k).$$
>
> The answer specifies the order of growth for each fixed dimension $k$.

```lean
theorem erdos_576 :
    (erdos_576.answer : ℕ → ℕ → ℝ) ∈
      {f | ∀ k : ℕ,
        (fun n : ℕ => (extremalNumber n (hypercube k) : ℝ)) =Θ[atTop] f k}
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L53).

## `Erdos576.erdos_576.variants.three_dimensional`

Open: stated without proof.

> In [Er74c], [Er81], and [Er93], Erdős asked whether
> $\mathrm{ex}(n;Q_3)\asymp n^{8/5}$.

```lean
theorem erdos_576.variants.three_dimensional :
    (fun n : ℕ => (extremalNumber n (hypercube 3) : ℝ)) =Θ[atTop]
        (fun n : ℕ => (n : ℝ) ^ (8 / 5 : ℝ))
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L64).

## `Erdos576.erdos_576.variants.lower_bound`

Solved: stated here without proof.

> Erdős and Simonovits [ErSi70] proved that
> $(1/2+o(1))n^{3/2}\leq\mathrm{ex}(n;Q_3)$.

```lean
theorem erdos_576.variants.lower_bound :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop,
      (1 / 2 - ε) * (n : ℝ) ^ (3 / 2 : ℝ) ≤
        (extremalNumber n (hypercube 3) : ℝ)
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 74](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L74).

## `Erdos576.erdos_576.variants.upper_bound`

Solved: stated here without proof.

> Erdős and Simonovits [ErSi70] proved that $\mathrm{ex}(n;Q_3)\ll n^{8/5}$.

```lean
theorem erdos_576.variants.upper_bound :
    (fun n : ℕ => (extremalNumber n (hypercube 3) : ℝ)) =O[atTop]
      (fun n : ℕ => (n : ℝ) ^ (8 / 5 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L84).

## `Erdos576.erdos_576.variants.missing_edge`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000123](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000123).

> Erdős and Simonovits [ErSi70] also showed that if $Q_3'$ is the cube with one edge
> missing then $\mathrm{ex}(n;Q_3')\asymp n^{3/2}$.

```lean
theorem erdos_576.variants.missing_edge :
    ∀ e ∈ (hypercube 3).edgeSet,
      (fun n : ℕ => (extremalNumber n ((hypercube 3).deleteEdges {e}) : ℝ)) =Θ[atTop]
        (fun n : ℕ => (n : ℝ) ^ (3 / 2 : ℝ))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 96](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L96).

## `Erdos576.erdos_576.variants.sudakov_tomon`

Solved: stated here without proof.

> Sudakov and Tomon [SuTo22] proved that $\mathrm{ex}(n;Q_k)=o(n^{2-1/k})$ for $k\geq 3$.

```lean
theorem erdos_576.variants.sudakov_tomon (k : ℕ) (hk : 3 ≤ k) :
    (fun n : ℕ => (extremalNumber n (hypercube k) : ℝ)) =o[atTop]
      (fun n : ℕ => (n : ℝ) ^ (2 - 1 / (k : ℝ)))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 106](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L106).

## `Erdos576.erdos_576.variants.janzer_sudakov`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000055](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000055).

> Janzer and Sudakov [JaSu22] proved that
> $\mathrm{ex}(n;Q_k)\ll_k n^{2-1/(k-1)+1/((k-1)2^{k-1})}$ for $k\geq 3$.

```lean
theorem erdos_576.variants.janzer_sudakov (k : ℕ) (hk : 3 ≤ k) :
    (fun n : ℕ => (extremalNumber n (hypercube k) : ℝ)) =O[atTop]
      (fun n : ℕ => (n : ℝ) ^
        (2 - 1 / ((k : ℝ) - 1) + 1 / (((k : ℝ) - 1) * (2 : ℝ) ^ (k - 1))))
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/576.lean, line 117](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean#L117).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/576.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/576.lean)
- [erdosproblems.com/576](https://www.erdosproblems.com/576)
