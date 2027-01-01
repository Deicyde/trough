---
declaration: theorem
origin: cited
lean: HarmoniousTree.graham_sloane_harmonious_tree, HarmoniousTree.chang_hsu_rogers_harmonious_tree
statement: formalized
---

# The Graham–Sloane harmonious tree conjecture

> *References:*
> - [Wikipedia: Graph labeling](https://en.wikipedia.org/wiki/Graph_labeling#Harmonious_labelings)
> - R. L. Graham and N. J. A. Sloane, *On additive bases and harmonious graphs*, SIAM J. Algebraic
>   Discrete Methods 1 (1980), 382–404, Sections 3 and 5.
>   [PDF](https://mathweb.ucsd.edu/~ronspubs/80_07_harmonious.pdf)
> - G. J. Chang, D. F. Hsu, and D. G. Rogers, *Additive variations on a graceful theme: some results
>   on harmonious and other related graphs*, Congr. Numer. 32 (1981), 181–197.
> - A. Müyesser and A. Pokrovskiy, *On the Graham–Sloane harmonious labelling conjecture*,
>   [arXiv:2509.05280](https://arxiv.org/abs/2509.05280) (Conjectures 1.1 and 1.3).
>
> Let $T$ be a tree with $n \ge 2$ vertices and $m = n - 1$ edges. In Graham and Sloane's original
> formulation (1980), a *harmonious labeling* of $T$ is a surjection $f : V(T) \to \mathbb{Z}/(n-1)\mathbb{Z}$
> (so that exactly one vertex label is repeated) whose induced edge sums $f(u) + f(v)$ are pairwise
> distinct in $\mathbb{Z}/(n-1)\mathbb{Z}$. Graham and Sloane conjectured that every tree has such a
> labeling.
>
> A stronger bijective variant, attributed to Chang, Hsu, and Rogers (Conjecture 1.3 in
> Müyesser–Pokrovskiy), asks for a bijection $f : V(T) \to \mathbb{Z}/n\mathbb{Z}$ whose edge sums
> $f(u) + f(v)$ are pairwise distinct in $\mathbb{Z}/n\mathbb{Z}$. As explained following Definition 1.2
> of Müyesser–Pokrovskiy, the bijective variant implies the original Graham–Sloane conjecture by
> deleting and reinserting a leaf. Müyesser and Pokrovskiy (2025) proved the conjecture for trees of
> bounded degree; the general case remains open.

*Quoted from [FormalConjectures/Wikipedia/HarmoniousTree.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HarmoniousTree.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 5 test statements, counted here but not shown.

## `HarmoniousTree.graham_sloane_harmonious_tree`

Open: stated without proof.

> **The Graham–Sloane harmonious tree conjecture (1980).** Every tree with at least one edge has a
> surjective labeling by $\mathbb{Z}/(n-1)\mathbb{Z}$ whose edge sums are pairwise distinct.

```lean
theorem graham_sloane_harmonious_tree {V : Type*} [Fintype V] (T : SimpleGraph V)
    [DecidableRel T.Adj] (hT : T.IsTree) (hn : 2 ≤ Fintype.card V) :
    HasHarmoniousTreeLabeling T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/HarmoniousTree.lean, line 79](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HarmoniousTree.lean#L79).

## `HarmoniousTree.chang_hsu_rogers_harmonious_tree`

Open: stated without proof.

> **The Chang–Hsu–Rogers bijective harmonious tree conjecture.** Every tree on $n$ vertices has a
> bijective labeling by $\mathbb{Z}/n\mathbb{Z}$ whose edge sums are pairwise distinct.

```lean
theorem chang_hsu_rogers_harmonious_tree {V : Type*} [Fintype V] (T : SimpleGraph V)
    [DecidableRel T.Adj] (hT : T.IsTree) : HasBijectiveHarmoniousLabeling T
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/HarmoniousTree.lean, line 89](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HarmoniousTree.lean#L89).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/HarmoniousTree.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/HarmoniousTree.lean)
- [Wikipedia: Graph labeling](https://en.wikipedia.org/wiki/Graph_labeling#Harmonious_labelings)
