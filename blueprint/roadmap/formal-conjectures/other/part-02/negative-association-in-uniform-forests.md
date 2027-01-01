---
declaration: theorem
origin: cited
lean: UniformForests.uniform_forests_negative_association, UniformForests.uniform_forests_negative_association.variants.factor_two, UniformForests.uniform_forests_negative_association.variants.card_le_eight, UniformForests.uniform_forests_negative_association.variants.complete, UniformForests.uniform_forests_negative_association.variants.spanning_tree
statement: formalized
---

# Negative association in uniform forests

> Let $F$ be a forest of a finite graph $G$ (an acyclic set of edges) chosen uniformly at random.
> The conjecture says that for distinct edges $e$ and $f$,
> $P(e \in F \mid f \in F) \le P(e \in F)$ [Pe00], [GW04]; see also [SW08]. Equivalently, if
> $N(X)$ is the number of forests containing all edges of $X$, then
> $N(\{e, f\}) \, N(\emptyset) \le N(\{e\}) \, N(\{f\})$ [GW04, (1.2)].
>
> The analogue for uniform spanning trees is a theorem going back to Kirchhoff [FM92]. For forests
> the conjecture is open [Pu26]. It holds for graphs with at most $8$ vertices [GW04, Theorem 1.5],
> for complete graphs with many vertices [St11] and with a factor $2$ on the right-hand side
> [BH20]. Recent preprints claim the case where $e$ and $f$ share a vertex [Pu26], all complete
> graphs [Gu26] and complete bipartite graphs [CF26].
>
> The statement follows [GW04]: graphs are simple, $e \ne f$, and the inequality is in counting
> form. The Open Problem Garden page omits $e \ne f$, which is needed since the empty forest gives
> $P(e \in F) < 1$. The weighted version, which covers multigraphs, is [Pu26, Conjecture 1.1].
>
> *References:*
> * [Open Problem Garden](https://www.openproblemgarden.org/op/negative_association_in_uniform_forests)
> * [Pe00] Pemantle, R. (2000). "Towards a theory of negative dependence." *J. Math. Phys.* 41,
>   pp. 1371--1390. [arXiv:math/0404095](https://arxiv.org/abs/math/0404095)
> * [GW04] Grimmett, G. R., Winkler, S. N. (2004). "Negative association in uniform forests and
>   connected graphs." *Random Structures Algorithms* 24, pp. 444--460.
>   [arXiv:math/0302185](https://arxiv.org/abs/math/0302185)
> * [FM92] Feder, T., Mihail, M. (1992). "Balanced matroids." *Proc. 24th ACM STOC*, pp. 26--38.
> * [SW08] Semple, C., Welsh, D. (2008). "Negative correlation in graphs and matroids."
>   *Combin. Probab. Comput.* 17, pp. 423--435.
> * [St11] Stark, D. (2011). "The edge correlation of random forests." *Ann. Comb.* 15,
>   pp. 529--539.
> * [BH20] Brändén, P., Huh, J. (2020). "Lorentzian polynomials." *Ann. of Math.* 192,
>   pp. 821--891. [arXiv:1902.03719](https://arxiv.org/abs/1902.03719)
> * [Gu26] Gupta, A. (2026). "Edges of the uniform random forest of $K_n$ are pairwise negatively
>   correlated for every $n$." [arXiv:2609.26134](https://arxiv.org/abs/2609.26134)
> * [CF26] Cao, Y., Fu, H. (2026). "Negative edge correlation in complete bipartite graphs."
>   [arXiv:2610.36749](https://arxiv.org/abs/2610.36749)
> * [Pu26] Purbhoo, K. (2026). "Negative correlation for spanning forests."
>   [arXiv:2612.21051](https://arxiv.org/abs/2612.21051)

*Quoted from [FormalConjectures/Other/UniformForests.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 5 research or textbook statements: 1 open and 4 solved. It also has 1 API statement, counted here but not shown.

## `UniformForests.uniform_forests_negative_association`

Open: stated without proof.

> **Negative association in uniform forests.** For distinct edges $e$ and $f$ of a finite graph
> $G$, $N(\{e, f\}) \, N(\emptyset) \le N(\{e\}) \, N(\{f\})$, where $N(X)$ counts the forests of
> $G$ containing $X$ [Pe00], [GW04].

```lean
theorem uniform_forests_negative_association :
    ∀ (V : Type) [Fintype V] (G : SimpleGraph V) (e f : Sym2 V),
      e ∈ G.edgeSet → f ∈ G.edgeSet → e ≠ f →
      numForests G {e, f} * numForests G ∅ ≤ numForests G {e} * numForests G {f}
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Other/UniformForests.lean, line 84](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean#L84).

## `UniformForests.uniform_forests_negative_association.variants.factor_two`

Solved: stated here without proof.

> The inequality holds with a factor $2$ on the right-hand side [BH20, Propositions 4.21 and
> 4.25].

```lean
theorem uniform_forests_negative_association.variants.factor_two (V : Type) [Fintype V]
    (G : SimpleGraph V) (e f : Sym2 V) (he : e ∈ G.edgeSet) (hf : f ∈ G.edgeSet) (hef : e ≠ f) :
    numForests G {e, f} * numForests G ∅ ≤ 2 * (numForests G {e} * numForests G {f})
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Other/UniformForests.lean, line 93](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean#L93).

## `UniformForests.uniform_forests_negative_association.variants.card_le_eight`

Solved: stated here without proof.

> The conjecture holds for graphs with at most $8$ vertices, by computer [GW04, Theorem 1.5].

```lean
theorem uniform_forests_negative_association.variants.card_le_eight (V : Type) [Fintype V]
    (hV : Fintype.card V ≤ 8) (G : SimpleGraph V) (e f : Sym2 V) (he : e ∈ G.edgeSet)
    (hf : f ∈ G.edgeSet) (hef : e ≠ f) :
    numForests G {e, f} * numForests G ∅ ≤ numForests G {e} * numForests G {f}
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Other/UniformForests.lean, line 100](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean#L100).

## `UniformForests.uniform_forests_negative_association.variants.complete`

Solved: stated here without proof.

> The conjecture holds for the complete graph $K_n$ for all large $n$ [St11].

```lean
theorem uniform_forests_negative_association.variants.complete :
    ∀ᶠ n : ℕ in Filter.atTop, ∀ e f : Sym2 (Fin n), e ∈ (⊤ : SimpleGraph (Fin n)).edgeSet →
      f ∈ (⊤ : SimpleGraph (Fin n)).edgeSet → e ≠ f →
      numForests (⊤ : SimpleGraph (Fin n)) {e, f} * numForests (⊤ : SimpleGraph (Fin n)) ∅ ≤
        numForests (⊤ : SimpleGraph (Fin n)) {e} * numForests (⊤ : SimpleGraph (Fin n)) {f}
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Other/UniformForests.lean, line 108](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean#L108).

## `UniformForests.uniform_forests_negative_association.variants.spanning_tree`

Solved: stated here; a Lean proof is at [https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-22-000056).

> The analogue for spanning trees holds: for distinct edges $e$ and $f$, the edges of a
> uniformly random spanning tree are negatively correlated [FM92]. For disconnected graphs both
> sides vanish.

```lean
theorem uniform_forests_negative_association.variants.spanning_tree (V : Type) [Fintype V]
    (G : SimpleGraph V) (e f : Sym2 V) (he : e ∈ G.edgeSet) (hf : f ∈ G.edgeSet) (hef : e ≠ f) :
    {T : SimpleGraph V | T ≤ G ∧ T.IsTree ∧ {e, f} ⊆ T.edgeSet}.ncard *
        {T : SimpleGraph V | T ≤ G ∧ T.IsTree}.ncard ≤
      {T : SimpleGraph V | T ≤ G ∧ T.IsTree ∧ e ∈ T.edgeSet}.ncard *
        {T : SimpleGraph V | T ≤ G ∧ T.IsTree ∧ f ∈ T.edgeSet}.ncard
```

Category `research solved`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [60 Probability theory and stochastic processes](../../by-subject/part-02/60-probability-theory-and-stochastic-processes/README.md). Declared in [FormalConjectures/Other/UniformForests.lean, line 121](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean#L121).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/UniformForests.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Other/UniformForests.lean)
- [Open Problem Garden](https://www.openproblemgarden.org/op/negative_association_in_uniform_forests)
