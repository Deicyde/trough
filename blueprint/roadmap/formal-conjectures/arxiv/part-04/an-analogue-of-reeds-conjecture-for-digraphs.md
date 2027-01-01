---
declaration: theorem
origin: cited
lean: Arxiv.«2407.05827».dichromatic_number_le
statement: formalized
---

# An analogue of Reed's conjecture for digraphs

> The dichromatic number $\vec\chi(D)$ of a digraph $D$ is the least number of colours needed to
> partition $V(D)$ into sets that induce acyclic subdigraphs. A biclique is a set of vertices that
> are pairwise joined by arcs in both directions, and $\overleftrightarrow\omega(D)$ is the size of
> a largest biclique. Let $\tilde\Delta(D) = \max_v \sqrt{d^+(v) d^-(v)}$. The paper conjectures
> that $\vec\chi(D) \le \lceil (\tilde\Delta(D) + 1 + \overleftrightarrow\omega(D)) / 2 \rceil$
> for every digraph $D$. For symmetric digraphs this is Reed's conjecture.
>
> *Reference:* [An analogue of Reed's conjecture for digraphs](https://arxiv.org/abs/2407.05827)
>
> **An analogue of Reed's conjecture for digraphs**
> by *Ken-ichi Kawarabayashi, Lucas Picasarri-Arrieta*

*Quoted from [FormalConjectures/Arxiv/2407.05827/ReedConjectureDigraphs.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2407.05827/ReedConjectureDigraphs.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2407.05827».dichromatic_number_le`

Open: stated without proof.

> **Conjecture (Kawarabayashi, Picasarri-Arrieta).** Every loopless finite digraph $D$ can be
> partitioned into at most $\lceil (\tilde\Delta(D) + 1 + \overleftrightarrow\omega(D)) / 2 \rceil$
> sets inducing acyclic subdigraphs.

```lean
theorem dichromatic_number_le (D : Digraph V) (hD : ∀ v, ¬ D.Adj v v) :
    ∃ c : V → Fin ⌈(deltaTilde D + 1 + bicliqueNumber D) / 2⌉₊,
      ∀ i, D.IsAcyclicSet {v | c v = i}
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2407.05827/ReedConjectureDigraphs.lean, line 58](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2407.05827/ReedConjectureDigraphs.lean#L58).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2407.05827/ReedConjectureDigraphs.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2407.05827/ReedConjectureDigraphs.lean)
- [An analogue of Reed's conjecture for digraphs](https://arxiv.org/abs/2407.05827)
