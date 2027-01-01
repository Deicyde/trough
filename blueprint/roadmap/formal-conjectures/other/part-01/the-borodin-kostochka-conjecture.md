---
declaration: theorem
origin: cited
lean: BorodinKostochkaConjecture.borodin_kostochka_conjecture, BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.reed, BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.large_degree, BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.claw_free, BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.big_cliques
statement: formalized
---

# The Borodin–Kostochka conjecture

> Brooks' theorem gives $\chi(G) \le \Delta(G)$ for every graph with $\Delta(G) \ge 3$ that contains
> no $K_{\Delta(G) + 1}$. Borodin and Kostochka conjectured that, for $\Delta(G) \ge 9$, the bound
> drops to $\Delta(G) - 1$ unless $G$ contains $K_{\Delta(G)}$ [BK77]. The value $9$ is best
> possible: the lexicographic product $C_5[K_3]$ has $\Delta = 8$, $\omega = 6$ and $\chi = 8$.
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/the_borodin_kostochka_conjecture)
> * [BK77] Borodin, O. V., Kostochka, A. V. (1977). "On an upper bound of a graph's chromatic
>   number, depending on the graph's degree and density." *J. Combin. Theory Ser. B* 23,
>   pp. 247--250.
> * [Re99] Reed, B. (1999). "A strengthening of Brooks' theorem." *J. Combin. Theory Ser. B* 76,
>   pp. 136--149.
> * [CR13] Cranston, D. W., Rabern, L. (2013). "Coloring claw-free graphs with $\Delta - 1$ colors."
>   *SIAM J. Discrete Math.* 27, pp. 534--549. [arXiv:1206.1269](https://arxiv.org/abs/1206.1269)
> * [CR15] Cranston, D. W., Rabern, L. (2015). "Graphs with $\chi = \Delta$ have big cliques."
>   *SIAM J. Discrete Math.* 29, pp. 1792--1814. [arXiv:1305.3526](https://arxiv.org/abs/1305.3526)
> * [LSWZ26] Liu, F., Sun, S., Wang, Y., Zeng, J. (2026). "On the Borodin–Kostochka conjecture for
>   graphs with large maximum degree." arXiv preprint.
>   [arXiv:2603.16670](https://arxiv.org/abs/2603.16670)

*Quoted from [FormalConjectures/Other/BorodinKostochkaConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 1 open and 4 solved.

## `BorodinKostochkaConjecture.borodin_kostochka_conjecture`

Open: stated without proof.

> **The Borodin–Kostochka conjecture.** Every finite graph $G$ with maximum degree
> $\Delta(G) \ge 9$ satisfies $\chi(G) \le \max\{\omega(G), \Delta(G) - 1\}$ [BK77].

```lean
theorem borodin_kostochka_conjecture :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      9 ≤ G.maxDegree →
      G.chromaticNumber ≤ (max G.cliqueNum (G.maxDegree - 1) : ℕ)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/BorodinKostochkaConjecture.lean, line 55](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean#L55).

## `BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.reed`

Solved: stated here without proof.

> Reed proved the conjecture for graphs with maximum degree at least $10^{14}$ [Re99].

```lean
theorem borodin_kostochka_conjecture.variants.reed :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      10 ^ 14 ≤ G.maxDegree →
      G.chromaticNumber ≤ (max G.cliqueNum (G.maxDegree - 1) : ℕ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/BorodinKostochkaConjecture.lean, line 63](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean#L63).

## `BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.large_degree`

Solved: stated here without proof.

> Liu, Sun, Wang and Zeng lowered Reed's threshold: every graph with
> $\Delta(G) \ge 5.3 \cdot 10^6$ and $\omega(G) < \Delta(G)$ satisfies $\chi(G) \le \Delta(G) - 1$
> [LSWZ26] (arXiv preprint).

```lean
theorem borodin_kostochka_conjecture.variants.large_degree :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      5300000 ≤ G.maxDegree → G.cliqueNum < G.maxDegree →
      G.chromaticNumber ≤ (G.maxDegree - 1 : ℕ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/BorodinKostochkaConjecture.lean, line 73](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean#L73).

## `BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.claw_free`

Solved: stated here without proof.

> The conjecture holds for claw-free graphs: a claw-free graph with $\Delta(G) \ge 9$ and no
> clique on $\Delta(G)$ vertices is $(\Delta(G) - 1)$-colourable [CR13].

```lean
theorem borodin_kostochka_conjecture.variants.claw_free :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      ¬ (completeBipartiteGraph (Fin 1) (Fin 3)).IsIndContained G →
      9 ≤ G.maxDegree → G.cliqueNum < G.maxDegree →
      G.chromaticNumber ≤ (G.maxDegree - 1 : ℕ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/BorodinKostochkaConjecture.lean, line 82](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean#L82).

## `BorodinKostochkaConjecture.borodin_kostochka_conjecture.variants.big_cliques`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000197](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000197).

> If $\Delta(G) \ge 13$ and $\omega(G) \le \Delta(G) - 4$, then $\chi(G) \le \Delta(G) - 1$
> [CR15].

```lean
theorem borodin_kostochka_conjecture.variants.big_cliques :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
      13 ≤ G.maxDegree → G.cliqueNum + 4 ≤ G.maxDegree →
      G.chromaticNumber ≤ (G.maxDegree - 1 : ℕ)
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/BorodinKostochkaConjecture.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean#L93).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/BorodinKostochkaConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/BorodinKostochkaConjecture.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/the_borodin_kostochka_conjecture)
