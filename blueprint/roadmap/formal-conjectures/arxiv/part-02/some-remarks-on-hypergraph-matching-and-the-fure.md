---
declaration: theorem
origin: cited
lean: Arxiv.«2011.07097».fks_conjecture
statement: formalized
---

# Some remarks on hypergraph matching and the Füredi-Kahn-Seymour conjecture

> *Reference:* [arXiv:2011.07097](https://arxiv.org/abs/2011.07097)
> **Some remarks on hypergraph matching and the Füredi-Kahn-Seymour conjecture**
> by *Nikhil Bansal, David G. Harris*

*Quoted from [FormalConjectures/Arxiv/2011.07097/FKSConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2011.07097/FKSConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2011.07097».fks_conjecture`

Open: stated without proof.

> **Füredi-Kahn-Seymour conjecture** (primal form, Conjecture 1.1).
> Let $E$ be a finite set of nonempty edges on a vertex type `V`, and let `x : Finset V → ℝ` be a
> fractional matching, i.e. $x \ge 0$ on $E$ and $\sum_{e \ni v} x(e) \le 1$ for every vertex $v$.
> Then for every weight function $w \ge 0$ on $E$ there is a matching $M \subseteq E$ (a family of
> pairwise disjoint edges) with
> $\sum_{e \in M} (|e| - 1 + 1/|e|) w(e) \ge \sum_{e \in E} w(e) \cdot x(e)$.
>
> This is known for uniform hypergraphs, and for hypergraphs of rank at most $3$.

```lean
theorem fks_conjecture {V : Type*} [DecidableEq V] (E : Finset (Finset V))
    (hE : ∀ e ∈ E, e.Nonempty) (x w : Finset V → ℝ)
    (hx : ∀ e ∈ E, 0 ≤ x e) (hw : ∀ e ∈ E, 0 ≤ w e)
    (hxv : ∀ v : V, ∑ e ∈ E with v ∈ e, x e ≤ 1) :
    ∃ M ⊆ E, (M : Set (Finset V)).PairwiseDisjoint id ∧
      ∑ e ∈ E, w e * x e ≤ ∑ e ∈ M, ((e.card : ℝ) - 1 + 1 / e.card) * w e
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2011.07097/FKSConjecture.lean, line 41](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2011.07097/FKSConjecture.lean#L41).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2011.07097/FKSConjecture.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2011.07097/FKSConjecture.lean)
- [arXiv:2011.07097](https://arxiv.org/abs/2011.07097)
