---
declaration: theorem
origin: cited
lean: Arxiv.«2511.02892».strong_colouring_cycles_four, Arxiv.«2511.02892».strong_colouring_cycles_four.variants.two_mul
statement: formalized
---

# Strong colouring for maximum degree 2

> Let $G$ be a graph and let $H$ be a disjoint union of cliques $K_k$ on the same vertex set. The
> graph $G$ is *strongly $k$-colourable* if $G \cup H$ is $k$-colourable for every such $H$.
> We describe $H$ by a map `p` whose fibres are the cliques: two distinct vertices `u` and `v`
> are adjacent in $H$ if and only if `p u = p v`.
>
> *References:*
> - P. Haxell, *Strong colouring for maximum degree 2*, Problem 3.1 in A. Onderko (ed.), *Open
>   problems of the 33rd Workshop on Cycles and Colourings*,
>   [arXiv:2511.02892](https://arxiv.org/abs/2511.02892) (2025).
> - P. E. Haxell, *On the strong chromatic number*, Combinatorics, Probability and Computing 13 (6)
>   (2004), 857–865.

*Quoted from [FormalConjectures/Arxiv/2511.02892/StrongColouring.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/StrongColouring.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 2 test statements, counted here but not shown.

## `Arxiv.«2511.02892».strong_colouring_cycles_four`

Open: stated without proof.

> Let $G$ be a disjoint union of cycles and let $H$ be a disjoint union of copies of $K_4$.
> Is $G \cup H$ $4$-colourable? ([Problem 3.1](https://arxiv.org/pdf/2511.02892#page=4))
>
> The graphs share the finite vertex set `V`, and every vertex lies in one copy of $K_4$. The
> cycles of $G$ need not cover `V`, so every vertex has degree $0$ or $2$ in $G$.

```lean
theorem strong_colouring_cycles_four :
    ∀ (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (p : V → V),
      (∀ v, G.degree v = 0 ∨ G.degree v = 2) →
      (∀ v, {w | p w = p v}.ncard = 4) →
      (G ⊔ cliquesOf p).Colorable 4
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2511.02892/StrongColouring.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/StrongColouring.lean#L52).

## `Arxiv.«2511.02892».strong_colouring_cycles_four.variants.two_mul`

Open: stated without proof.

> The general question of which [Problem 3.1](https://arxiv.org/pdf/2511.02892#page=4) is a
> special case: let $G$ have maximum degree $d$ and let $H$ be a disjoint union of copies of
> $K_{2d}$. Is $G \cup H$ $2d$-colourable?
>
> A positive answer is known as the strong colouring conjecture. Haxell (2004) proved the
> statement with $3d - 1$ in place of $2d$. The value $2d$ would be best possible.

```lean
theorem strong_colouring_cycles_four.variants.two_mul :
    ∀ (d : ℕ) (V : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj] (p : V → V),
      1 ≤ d → (∀ v, G.degree v ≤ d) →
      (∀ v, {w | p w = p v}.ncard = 2 * d) →
      (G ⊔ cliquesOf p).Colorable (2 * d)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2511.02892/StrongColouring.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/StrongColouring.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2511.02892/StrongColouring.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2511.02892/StrongColouring.lean)
- [arXiv:2511.02892](https://arxiv.org/abs/2511.02892)
