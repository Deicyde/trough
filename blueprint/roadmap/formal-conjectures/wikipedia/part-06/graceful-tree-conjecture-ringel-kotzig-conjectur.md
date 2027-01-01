---
declaration: theorem
origin: cited
lean: GracefulLabeling.graceful_tree_conjecture
statement: formalized
---

# Graceful Tree Conjecture (Ringel–Kotzig conjecture)

> *Reference:* [Wikipedia/Graceful_labeling](https://en.wikipedia.org/wiki/Graceful_labeling)
>
> Conjectured by Ringel (1963) and Kotzig; formalized by Rosa (1967).

*Quoted from [FormalConjectures/Wikipedia/GracefulLabeling.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GracefulLabeling.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 2 test statements, counted here but not shown.

## `GracefulLabeling.graceful_tree_conjecture`

Open: stated without proof.

> Every tree admits a graceful labeling.
>
> A graceful labeling of a tree $T$ with $m$ edges is an injective map $f : V \to \{0, \dots, m\}$
> such that the multiset of absolute differences $|f(u) - f(v)|$ over edges $\{u,v\}$ of $T$
> equals $\{1, \dots, m\}$.

```lean
theorem graceful_tree_conjecture {V : Type*} [Fintype V] [DecidableEq V]
    (T : SimpleGraph V) [DecidableRel T.Adj] (hT : T.IsTree) :
    T.IsGraceful
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Wikipedia/GracefulLabeling.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GracefulLabeling.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Wikipedia/GracefulLabeling.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Wikipedia/GracefulLabeling.lean)
- [Wikipedia/Graceful_labeling](https://en.wikipedia.org/wiki/Graceful_labeling)
