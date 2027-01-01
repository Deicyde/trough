---
declaration: theorem
origin: cited
lean: Arxiv.«2312.15956».rainbow_turan_density_algebraic, Arxiv.«2312.15956».rainbow_turan_density_tree_algebraic
statement: formalized
---

# Rainbow Turán densities are algebraic

> A graph system is a tuple $G = (G_1, \dots, G_k)$ of graphs on a common vertex set. A graph $H$ is a
> rainbow subgraph of $G$ if its edges can be assigned distinct indices $i$ so that each edge lies in
> the corresponding $G_i$. The rainbow Turán number $\mathrm{ex}^*_k(n, H)$ is the largest $m$ such
> that some $n$-vertex graph system with every $|E(G_i)| \ge m$ has no rainbow copy of $H$, and the
> rainbow Turán density is $\pi^*_k(H) = \lim \mathrm{ex}^*_k(n, H) / C(n, 2)$. The limit exists for
> every $H$, and unlike the classical Turán density it can be irrational.
>
> Im, Kim, Lee and Seo conjecture that $\pi^*_k(H)$ is always an algebraic number, and prove this when
> $H$ is a tree.
>
> *Reference:* [On rainbow Turán Densities of Trees](https://arxiv.org/abs/2312.15956)
>
> **On rainbow Turán Densities of Trees**
> by *Seonghyuk Im, Jaehoon Kim, Hyunwoo Lee and Haesong Seo*

*Quoted from [FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 1 open and 1 solved.

## `Arxiv.«2312.15956».rainbow_turan_density_algebraic`

Open: stated without proof.

> **Conjecture (Im–Kim–Lee–Seo).** For every $k \ge 1$ and every finite graph $H$, the rainbow
> Turán density $\pi^*_k(H)$ is an algebraic number.

```lean
theorem rainbow_turan_density_algebraic (k : ℕ) (hk : 0 < k) {W : Type} [Finite W]
    (H : SimpleGraph W) : RainbowTuranDensityAlgebraic k H
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean#L69).

## `Arxiv.«2312.15956».rainbow_turan_density_tree_algebraic`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000086](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000086).

> The conjecture holds when $H$ is a tree.

```lean
theorem rainbow_turan_density_tree_algebraic (k : ℕ) (hk : 0 < k) {W : Type} [Finite W]
    (T : SimpleGraph W) (hT : T.IsTree) : RainbowTuranDensityAlgebraic k T
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean, line 76](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean#L76).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2312.15956/RainbowTuranDensity.lean)
- [On rainbow Turán Densities of Trees](https://arxiv.org/abs/2312.15956)
