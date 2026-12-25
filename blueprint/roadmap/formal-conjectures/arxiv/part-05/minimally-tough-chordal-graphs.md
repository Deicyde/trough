---
declaration: theorem
origin: cited
lean: Arxiv.«2603.05100».no_minimally_tough_chordal_above_one
statement: formalized
---

# Minimally tough chordal graphs

> A graph is minimally $t$-tough if its toughness is $t$ and deleting any edge lowers the
> toughness. Dallard et al. conjectured that no non-complete chordal graph is minimally $t$-tough for
> any $t > 1/2$ ([arXiv:2210.00383](https://arxiv.org/abs/2210.00383), Conjecture 1.2). Katona and
> Varga proved the range $1/2 < t \le 1$, so the case $t > 1$, formalized here, is still open. The
> paper below studies the larger class of weakly chordal graphs.
>
> *Reference:* [arxiv/2603.05100](https://arxiv.org/abs/2603.05100)
> **Minimal toughness in subclasses of weakly chordal graphs**
> by *J. Pascal Gollin, Martin Milanič and Laura Ogrin*

*Quoted from [FormalConjectures/Arxiv/2603.05100/MinimallyToughChordal.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2603.05100/MinimallyToughChordal.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2603.05100».no_minimally_tough_chordal_above_one`

Open: stated without proof.

> No finite non-complete chordal graph is minimally $t$-tough for any $t > 1$.
> `IsMinimallyTough` already excludes complete graphs.

```lean
theorem no_minimally_tough_chordal_above_one :
    ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsChordal →
      ∀ t : ℝ, 1 < t → ¬ IsMinimallyTough G t
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2603.05100/MinimallyToughChordal.lean, line 45](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2603.05100/MinimallyToughChordal.lean#L45).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2603.05100/MinimallyToughChordal.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Arxiv/2603.05100/MinimallyToughChordal.lean)
- [arxiv/2603.05100](https://arxiv.org/abs/2603.05100)
