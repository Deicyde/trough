---
declaration: theorem
origin: cited
lean: OverfullConjecture.overfull_conjecture, OverfullConjecture.overfull_conjecture.variants.vizing, OverfullConjecture.overfull_conjecture.variants.one_factorization, OverfullConjecture.overfull_conjecture.variants.class_two_of_isOverfull
statement: formalized
---

# The overfull conjecture (Chetwynd–Hilton 1986)

> *References:*
> * [Wikipedia](https://en.wikipedia.org/wiki/Overfull_graph)
> * [CH86] Chetwynd, A. G. and Hilton, A. J. W. (1986). "Star multigraphs with three vertices of
>   maximum degree." *Math. Proc. Cambridge Philos. Soc.* 100, pp. 303--317.
>   [PDF](https://eprints.lancs.ac.uk/id/eprint/19968/1/download2.pdf)
> * [Vi64] Vizing, V. G. (1964). "On an estimate of the chromatic class of a p-graph."
>   *Diskret. Analiz* 3, pp. 25--30.
> * [CKLOT16] Csaba, B., Kühn, D., Lo, A., Osthus, D. and Treglown, A. (2016). "Proof of the
>   1-factorization and Hamilton decomposition conjectures." *Mem. Amer. Math. Soc.* 244.
>   [arXiv:1401.4159](https://arxiv.org/abs/1401.4159)
> * [Pl98] Plantholt, M. (1998). "Overfull conjecture for graphs with high minimum degree."
>   *J. Graph Theory* 47, pp. 73--80.

*Quoted from [FormalConjectures/Wikipedia/OverfullConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OverfullConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 4 research or textbook statements: 1 open and 3 solved. It also has 1 API statement, counted here but not shown.

## `OverfullConjecture.overfull_conjecture`

Open: stated without proof.

> **The overfull conjecture (Chetwynd–Hilton [CH86]).**
>
> If $\Delta(G) > n/3$ then $G$ is class $1$ (its chromatic index equals $\Delta(G)$) if and
> only if $G$ contains no overfull subgraph with the same maximum degree.

```lean
theorem overfull_conjecture :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      Fintype.card V < 3 * G.maxDegree →
      (G.chromaticIndex = G.maxDegree ↔ ¬ HasOverfullSubgraph G)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OverfullConjecture.lean, line 64](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OverfullConjecture.lean#L64).

## `OverfullConjecture.overfull_conjecture.variants.vizing`

Solved: stated here without proof.

> **Vizing's theorem (1964).**
>
> Every finite simple graph satisfies $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.
>
> *Reference:* [Vi64].

```lean
theorem overfull_conjecture.variants.vizing
    {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] :
    G.maxDegree ≤ G.chromaticIndex ∧ G.chromaticIndex ≤ G.maxDegree + 1
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OverfullConjecture.lean, line 78](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OverfullConjecture.lean#L78).

## `OverfullConjecture.overfull_conjecture.variants.one_factorization`

Solved: stated here without proof.

> **The 1-factorization conjecture (proved for large $n$ by Csaba, Kühn, Lo, Osthus and
> Treglown 2016).**
>
> Every $d$-regular graph on an even number $n$ of vertices with $d \ge 2\lceil n/4 \rceil - 1$
> is class $1$, i.e. decomposes into perfect matchings. The overfull conjecture would imply this
> for all $n$.
>
> *Reference:* [CKLOT16].

```lean
theorem overfull_conjecture.variants.one_factorization :
    ∃ n₀ : ℕ, ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
      (d : ℕ), n₀ ≤ Fintype.card V → Even (Fintype.card V) → (∀ v, G.degree v = d) →
      2 * ((Fintype.card V + 3) / 4) - 1 ≤ d → G.chromaticIndex = d
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OverfullConjecture.lean, line 94](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OverfullConjecture.lean#L94).

## `OverfullConjecture.overfull_conjecture.variants.class_two_of_isOverfull`

Proved here.

> **An overfull graph is class 2 [CH86].**
>
> If $G$ is overfull then $\chi'(G) > \Delta(G)$: each colour class is a matching with at most
> $\lfloor n/2 \rfloor$ edges. This is the easy direction of the conjecture (with $S = V$).

```lean
theorem overfull_conjecture.variants.class_two_of_isOverfull
    {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (h : IsOverfull G) : G.maxDegree < G.chromaticIndex
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/OverfullConjecture.lean, line 126](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OverfullConjecture.lean#L126).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/OverfullConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/OverfullConjecture.lean)
- [Wikipedia](https://en.wikipedia.org/wiki/Overfull_graph)
