---
declaration: theorem
origin: cited
lean: LovaszPathRemoval.lovasz_path_removal, LovaszPathRemoval.lovasz_path_removal.variants.not_induced
statement: formalized
---

# Lovász's path removal conjecture

> Lovász conjectured that there is a function $f$ such that any two vertices of an
> $f(k)$-connected graph $G$ are joined by an induced path $P$ for which $G - V(P)$ is
> $k$-connected [Lo75], [Th83]. For $k = 1$, Tutte's theorem on peripheral cycles [Tu63, (2.3)]
> shows that $3$-connectivity suffices [Kr, part (a)]. For $k = 2$, Kriesell [Kr01] proved that
> $5$-connectivity suffices. Chen, Gould and Yu [CGY03, Theorem 8] proved the latter result
> without requiring $P$ to be induced. The existence of $f(k)$ is open for every $k \ge 3$
> [QY24], [LN26].
>
> Kawarabayashi, Lee, Reed and Wollan [KLRW08, Theorem 1.3] proved the edge version. For some
> $f(k) = O(k^4)$, any two vertices of an $f(k)$-connected graph $G$ are joined by an induced
> path $P$ such that $G - E(P)$ is $k$-connected.
>
> Kriesell distinguishes the versions with and without the requirement that $P$ be induced; the
> induced version implies the other, and whether they are equivalent is open [Kr].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/lovasz_path_removal_conjecture)
> * [Lo75] Lovász, L. (1975). Problem in *Recent Advances in Graph Theory* (ed. M. Fiedler),
>   Academia, Prague.
> * [Th83] Thomassen, C. (1983). "Graph decomposition with applications to subdivisions and path
>   systems modulo k." *J. Graph Theory* 7, pp. 261--271.
> * [Tu63] Tutte, W. T. (1963). "How to draw a graph." *Proc. London Math. Soc. (3)* 13,
>   pp. 743--767.
> * [Kr01] Kriesell, M. (2001). "Induced paths in 5-connected graphs." *J. Graph Theory* 36,
>   pp. 52--58.
> * [CGY03] Chen, G., Gould, R. J., Yu, X. (2003). "Graph connectivity after path removal."
>   *Combinatorica* 23, pp. 185--203.
> * [KLRW08] Kawarabayashi, K., Lee, O., Reed, B., Wollan, P. (2008). "A weaker version of Lovász'
>   path removal conjecture." *J. Combin. Theory Ser. B* 98, pp. 972--979.
> * [Kr] Kriesell, M. "Removable paths conjectures." Problem page,
>   https://users.fmf.uni-lj.si/mohar/Problems/P0504Kriesell1.pdf
> * [QY24] Qi, Y., Yan, J. (2024). "Removal paths avoiding vertices."
>   [arXiv:2402.12639](https://arxiv.org/abs/2402.12639)
> * [LN26] Liu, X., Ning, B. (2026). "Removable forests in k-connected and k-edge-connected
>   graphs." [arXiv:2611.23647](https://arxiv.org/abs/2611.23647)

*Quoted from [FormalConjectures/Other/LovaszPathRemoval.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/LovaszPathRemoval.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open.

## `LovaszPathRemoval.lovasz_path_removal`

Open: stated without proof.

> **Lovász's path removal conjecture.** There is a function $f$ such that any two vertices $x, y$
> of an $f(k)$-connected graph $G$ are joined by an induced path $P$ for which $G - V(P)$ is
> $k$-connected [Lo75].

```lean
theorem lovasz_path_removal :
    ∃ f : ℕ → ℕ, ∀ (k : ℕ) (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      IsKConnected G (f k) → ∀ x y : V, ∃ P : G.Walk x y,
        P.IsPath ∧ P.toSubgraph.IsInduced ∧ IsKConnected (G.induce {v | v ∉ P.support}) k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/LovaszPathRemoval.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/LovaszPathRemoval.lean#L72).

## `LovaszPathRemoval.lovasz_path_removal.variants.not_induced`

Open: stated without proof.

> The version without the requirement that the path be induced, as stated in [KLRW08]. It
> follows from `lovasz_path_removal`; whether the two are equivalent is open [Kr].

```lean
theorem lovasz_path_removal.variants.not_induced :
    ∃ f : ℕ → ℕ, ∀ (k : ℕ) (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V),
      IsKConnected G (f k) → ∀ x y : V, ∃ P : G.Walk x y,
        P.IsPath ∧ IsKConnected (G.induce {v | v ∉ P.support}) k
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/LovaszPathRemoval.lean, line 81](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/LovaszPathRemoval.lean#L81).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/LovaszPathRemoval.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/LovaszPathRemoval.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/lovasz_path_removal_conjecture)
