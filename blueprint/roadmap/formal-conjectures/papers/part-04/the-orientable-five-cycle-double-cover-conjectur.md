---
declaration: theorem
origin: cited
lean: OrientableFiveCycleDoubleCover.orientable_five_cycle_double_cover_conjecture
statement: formalized
---

# The orientable five-cycle double cover conjecture

> *References:*
> * [Ar84] D. Archdeacon, *Face colorings of embedded graphs*, J. Graph Theory **8** (1984), 387–398.
> * [Ja88] F. Jaeger, *Nowhere-zero flow problems*, Selected Topics in Graph Theory **3** (1988),
>   71–95.
> * [Ou26] S. Oum, *A proof of the cycle double cover conjecture by OpenAI: an exposition*,
>   [arXiv:2607.16356](https://arxiv.org/abs/2607.16356), Conjecture 21.

*Quoted from [FormalConjectures/Paper/OrientableFiveCycleDoubleCover.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/OrientableFiveCycleDoubleCover.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 9 test statements, counted here but not shown.

## `OrientableFiveCycleDoubleCover.orientable_five_cycle_double_cover_conjecture`

Open: stated without proof.

> The Archdeacon–Jaeger conjecture: every finite bridgeless graph has an orientable five-cycle
> double cover.
>
> The ordinary cycle double cover conjecture was claimed in 2026. The orientable five-cycle form
> remains open, and it would imply Tutte's five-flow conjecture.

```lean
theorem orientable_five_cycle_double_cover_conjecture
    {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hG : G.IsBridgeless) :
    HasOrientableFiveCycleDoubleCover G
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Paper/OrientableFiveCycleDoubleCover.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/OrientableFiveCycleDoubleCover.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/OrientableFiveCycleDoubleCover.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Paper/OrientableFiveCycleDoubleCover.lean)
- [arXiv:2607.16356](https://arxiv.org/abs/2607.16356)
