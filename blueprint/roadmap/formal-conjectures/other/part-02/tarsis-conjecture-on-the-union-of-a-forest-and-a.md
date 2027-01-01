---
declaration: theorem
origin: cited
lean: TarsiDegenerateUnion.tarsi_degenerate_union, TarsiDegenerateUnion.tarsi_degenerate_union.variants.klein_schonheim
statement: formalized
---

# Tarsi's conjecture on the union of a forest and a 2-degenerate graph

> A graph is $k$-degenerate if every nonempty subgraph has a vertex of degree at most $k$. Tarsi
> conjectured that the union of a forest and a $2$-degenerate graph is $5$-colourable. Six colours
> suffice, by taking the product of a $2$-colouring and a $3$-colouring. The bound $5$ is best
> possible, since $K_5$ is such a union. Klein and Schönheim [KS93, KS95] generalised the conjecture
> to unions of any finite number of degenerate graphs. Klein [Kl94] and Klein and Schönheim [KS95]
> obtained partial results. Tarsi's conjecture is described as open in [Bi24, p. 27] and
> [PA24, p. 205].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/coloring_the_union_of_degenerate_graphs)
> * [Kl94] Klein, R. (1994). "On the colorability of $m$-composed graphs." *Discrete Math.* 133,
>   pp. 181--190. [doi:10.1016/0012-365X(94)90025-6](https://doi.org/10.1016/0012-365X(94)90025-6)
> * [KS93] Klein, R. and Schönheim, J. (1993). "Decomposition of $K_n$ into degenerate graphs."
>   In *Combinatorics and Graph Theory* (Hefei, 1992), World Scientific, pp. 141--155.
> * [KS95] Klein, R. and Schönheim, J. (1995). "On the colorability of graphs decomposable into
>   degenerate graphs with specified degeneracy." *Australas. J. Combin.* 12, pp. 201--208.
>   [PDF](https://ajc.maths.uq.edu.au/pdf/12/ocr-ajc-v12-p201.pdf)
> * [Bi24] Bickle, A. (2024). "A survey of maximal $k$-degenerate graphs and $k$-trees."
>   *Theory Appl. Graphs*, pp. 1--73.
>   [doi:10.20429/tag.2024.000105](https://doi.org/10.20429/tag.2024.000105)
> * [PA24] Picasarri-Arrieta, L. (2024). "Digraph colouring." PhD thesis, Université Côte d'Azur.
>   [tel-04633967](https://theses.hal.science/tel-04633967)

*Quoted from [FormalConjectures/Other/TarsiDegenerateUnion.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/TarsiDegenerateUnion.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 2 research or textbook statements: 2 open. It also has 3 test statements, counted here but not shown.

## `TarsiDegenerateUnion.tarsi_degenerate_union`

Open: stated without proof.

> **Tarsi's conjecture.** The union of a $1$-degenerate graph (a forest) and a $2$-degenerate graph
> on the same finite vertex set is $5$-colourable.

```lean
theorem tarsi_degenerate_union (V : Type) [Fintype V] (G₁ G₂ : SimpleGraph V)
    (h₁ : G₁.IsDegenerate 1) (h₂ : G₂.IsDegenerate 2) : (G₁ ⊔ G₂).Colorable 5
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/TarsiDegenerateUnion.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/TarsiDegenerateUnion.lean#L58).

## `TarsiDegenerateUnion.tarsi_degenerate_union.variants.klein_schonheim`

Open: stated without proof.

> **The Klein–Schönheim conjecture** [KS95]. If $G_i$ is $m_i$-degenerate for $1 \le i \le s$, then
> the union of $G_1, \dots, G_s$ is colourable with
>
> $$\sum_i m_i + \left\lfloor \tfrac12\Bigl(1 + \sqrt{1 + 8 \sum_{i\lt j} m_i m_j}\Bigr)\right\rfloor$$
>
> colours. The integer square root `Nat.sqrt` gives the same floor.

```lean
theorem tarsi_degenerate_union.variants.klein_schonheim (V : Type) [Fintype V] (s : ℕ)
    (m : Fin s → ℕ) (G : Fin s → SimpleGraph V) (hG : ∀ i, (G i).IsDegenerate (m i)) :
    (⨆ i, G i).Colorable
      (∑ i, m i + (1 + Nat.sqrt (1 + 8 * ∑ j, ∑ i with i < j, m i * m j)) / 2)
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Other/TarsiDegenerateUnion.lean, line 69](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/TarsiDegenerateUnion.lean#L69).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/TarsiDegenerateUnion.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/TarsiDegenerateUnion.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/coloring_the_union_of_degenerate_graphs)
