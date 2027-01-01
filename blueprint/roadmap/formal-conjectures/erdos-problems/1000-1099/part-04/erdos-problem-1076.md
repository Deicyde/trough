---
declaration: theorem
origin: cited
lean: Erdos1076.erdos_1076, Erdos1076.erdos_1076.variants.five, Erdos1076.erdos_1076.variants.four, Erdos1076.erdos_1076.variants.up_to
statement: formalized
---

# Erdős Problem 1076

> *References:*
> - [erdosproblems.com/1076](https://www.erdosproblems.com/1076)
> - [BES73] Brown, W. G., Erdős, P. and Sós, V. T., *Some extremal problems on $r$-graphs*.
>   (1973), 53-63.
> - [BoWa19] Bohman, T. and Warnke, L., *Large girth approximate Steiner triple systems*.
>   J. Lond. Math. Soc. (2) (2019), 895-913.
> - [Er74c] Erdős, P., *Extremal problems on graphs and hypergraphs*. (1974), 75-84.
> - [GKLO20] Glock, S., Kühn, D., Lo, A. and Osthus, D., *On a conjecture of Erdős on locally
>   sparse Steiner triple systems*. Combinatorica (2020), 363-403.
> - [Gl19] Glock, S., *Triple systems with no three triples spanning at most five points*.
>   Bull. Lond. Math. Soc. (2019), 230-236.

*Quoted from [FormalConjectures/ErdosProblems/1076.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1076.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The problem's page on erdosproblems.com: [https://www.erdosproblems.com/1076](https://www.erdosproblems.com/1076).

The file states 4 research or textbook statements: 4 solved.

## `Erdos1076.erdos_1076`

Solved: stated here without proof.

> Let $k\geq 5$ and let $\mathcal{F}_k$ be the family of all $3$-uniform hypergraphs with $k$
> vertices and $k-2$ edges. Is it true that
>
> $$\mathrm{ex}_3(n,\mathcal{F}_k)\sim \frac{n^2}{6}?$$
>
> A question of Brown, Erdős, and Sós [BES73]. For the single family $\mathcal{F}_k$ stated here
> the answer is no: Glock [Gl19] proved that $\mathrm{ex}_3(n,\mathcal{F}_5)\sim \frac{n^2}{5}$,
> see `erdos_1076.variants.five`.
>
> The asymptotic $\frac{n^2}{6}$ holds when all of $\mathcal{F}_4,\ldots,\mathcal{F}_k$ are
> forbidden together, see `erdos_1076.variants.up_to`.

```lean
theorem erdos_1076 :
    ¬ ∀ k ≥ 5, (fun n : ℕ ↦ (ex n k : ℝ)) ~[atTop] fun n ↦ (n : ℝ) ^ 2 / 6
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1076.lean, line 70](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1076.lean#L70).

## `Erdos1076.erdos_1076.variants.five`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000045](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000045).

> Glock [Gl19] proved that the maximum number of edges of a $3$-uniform hypergraph on $n$ vertices
> in which no three edges span at most five vertices is $(1+o(1))\frac{n^2}{5}$.

```lean
theorem erdos_1076.variants.five :
    (fun n : ℕ ↦ (ex n 5 : ℝ)) ~[atTop] fun n ↦ (n : ℝ) ^ 2 / 5
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1076.lean, line 80](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1076.lean#L80).

## `Erdos1076.erdos_1076.variants.four`

Solved: stated here without proof.

> Brown, Erdős, and Sós [BES73] proved that $\mathrm{ex}_3(n,\mathcal{F}_4)\sim \frac{n^2}{6}$.

```lean
theorem erdos_1076.variants.four :
    (fun n : ℕ ↦ (ex n 4 : ℝ)) ~[atTop] fun n ↦ (n : ℝ) ^ 2 / 6
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1076.lean, line 88](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1076.lean#L88).

## `Erdos1076.erdos_1076.variants.up_to`

Solved: stated here without proof.

> Let $k\geq 5$. The maximum number of edges of a $3$-uniform hypergraph on $n$ vertices that
> contains no hypergraph with $j$ vertices and $j-2$ edges for any $4\leq j\leq k$ is
> $(1+o(1))\frac{n^2}{6}$.
>
> This was proved independently by Bohman and Warnke [BoWa19] and Glock, Kühn, Lo, and Osthus
> [GKLO20]. It is the approximate version of Erdős Problem 207.

```lean
theorem erdos_1076.variants.up_to :
    ∀ k ≥ 5, (fun n : ℕ ↦ (exUpTo n k : ℝ)) ~[atTop] fun n ↦ (n : ℝ) ^ 2 / 6
```

Category `research solved`; AMS [05 Combinatorics](../../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/ErdosProblems/1076.lean, line 101](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1076.lean#L101).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/ErdosProblems/1076.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/ErdosProblems/1076.lean)
- [erdosproblems.com/1076](https://www.erdosproblems.com/1076)
