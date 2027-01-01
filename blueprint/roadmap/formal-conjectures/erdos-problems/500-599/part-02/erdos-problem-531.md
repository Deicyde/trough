---
declaration: theorem
origin: cited
lean: Erdos531.erdos_531, Erdos531.erdos_531.variants.folkman, Erdos531.erdos_531.variants.erdos_spencer, Erdos531.erdos_531.variants.bentw
statement: formalized
---

# Erdős Problem 531

> The problem asks to estimate the two-colour Folkman number $F(k)$. We read this as asking for
> $F(k)$ up to a constant factor, with the unknown function `erdos_531.answer`. The known lower
> bounds are recorded as variants.
>
> *References:*
> - [erdosproblems.com/531](https://www.erdosproblems.com/531)
> - [Er73] Erdős, P., _Problems and results on combinatorial number theory_. A survey of
>   combinatorial theory (Proc. Internat. Sympos., Colorado State Univ., Fort Collins, Colo., 1971)
>   (1973), 117-138.
> - [ErSp89] Erdős, P. and Spencer, J., _Monochromatic sumsets_. J. Combin. Theory Ser. A 50
>   (1989), 162-163.
> - [GRS90] Graham, R. L., Rothschild, B. L. and Spencer, J. H., _Ramsey theory_, 2nd ed., Wiley
>   (1990).
> - [BENTW17] Balogh, J., Eberhard, S., Narayanan, B., Treglown, A. and Wagner, A. Z., _An improved
>   lower bound for Folkman's theorem_. Bull. Lond. Math. Soc. 49 (2017), 745-747.
>   [arXiv:1703.02473](https://arxiv.org/abs/1703.02473)

*Quoted from [FormalConjectures/ErdosProblems/531.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/531.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/531](https://www.erdosproblems.com/531).

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 4 test statements and 1 API statement, counted here but not shown.

## `Erdos531.erdos_531`

Open: stated without proof.

> Let $F(k)$ be the minimal $N$ such that if we two-colour $\{1, \ldots, N\}$ there is a set $A$ of
> size $k$ such that all subset sums $\sum_{a \in S} a$ (for $\emptyset \ne S \subseteq A$) are
> monochromatic. Estimate $F(k)$.
>
> As in [BENTW17], the subset sums must lie in $\{1, \ldots, N\}$, so that their colours are
> defined.

```lean
theorem erdos_531 : (fun k ↦ (F k : ℝ)) =Θ[atTop] erdos_531.answer
```

Category `research open`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/531.lean, line 131](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/531.lean#L131).

## `Erdos531.erdos_531.variants.folkman`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000031](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000031).

> Folkman's theorem: for every $k$ some $N$ satisfies `Forces k N`, so $F(k)$ exists. It was proved
> by Folkman and by Sanders, and it also follows from Rado's theorem; see [GRS90].

```lean
theorem erdos_531.variants.folkman (k : ℕ) : ∃ N, Forces k N
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/531.lean, line 141](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/531.lean#L141).

## `Erdos531.erdos_531.variants.erdos_spencer`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000031](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-03-000031).

> Erdős and Spencer [ErSp89] proved $F(k) \ge 2^{c k^2 / \log k}$ for some constant $c > 0$.

```lean
theorem erdos_531.variants.erdos_spencer :
    ∃ c > (0 : ℝ), ∀ᶠ k : ℕ in atTop, (2 : ℝ) ^ (c * k ^ 2 / Real.log k) ≤ F k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/531.lean, line 150](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/531.lean#L150).

## `Erdos531.erdos_531.variants.bentw`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000001](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-25-000001).

> Balogh, Eberhard, Narayanan, Treglown and Wagner [BENTW17] proved $F(k) \ge 2^{2^{k-1}/k}$.
> They state the bound for all $k \in \mathbb{N}$. With $A \subseteq \{1, \ldots, N\}$ as here,
> $F(1) = 1$ (`F_one`), so we require $k \ge 2$.

```lean
theorem erdos_531.variants.bentw (k : ℕ) (hk : 2 ≤ k) :
    (2 : ℝ) ^ ((2 : ℝ) ^ ((k : ℝ) - 1) / k) ≤ F k
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md), [11 Number theory](../../../by-subject/part-01/11-number-theory/README.md). Declared in [FormalConjectures/ErdosProblems/531.lean, line 161](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/531.lean#L161).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/531.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/531.lean)
- [erdosproblems.com/531](https://www.erdosproblems.com/531)
