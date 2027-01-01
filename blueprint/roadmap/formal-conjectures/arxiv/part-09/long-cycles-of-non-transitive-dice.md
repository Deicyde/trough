---
declaration: theorem
origin: cited
lean: Arxiv.«2612.35806».single_cycle
statement: formalized
---

# Long cycles of non-transitive dice

> Vadim Genkin,
> *Long non-transitive cycles of dice*.
>
> *References:*
> - [arXiv:2612.35806v1, Conjecture 11.2](https://arxiv.org/pdf/2612.35806v1#page=19)

*Quoted from [FormalConjectures/Arxiv/2612.35806/DiceCycles.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.35806/DiceCycles.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 1 test statement, counted here but not shown.

## `Arxiv.«2612.35806».single_cycle`

Open: stated without proof.

> Conjecture 11.2. Every packing can be matched in size by a single cycle,
> possibly on different dice. The reverse inequality follows since a single
> cycle is itself a packing.

```lean
theorem single_cycle (n : ℕ) (hn : 7 ≤ n) :
    ∀ (S : Finset (Fin n → ℕ)) (σ : Equiv.Perm S), Packing S σ →
      ∃ (T : Finset (Fin n → ℕ)) (τ : Equiv.Perm T), Packing T τ ∧ S.card ≤ T.card ∧
        ∀ X Y : T, ∃ k : ℕ, τ^[k] X = Y
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2612.35806/DiceCycles.lean, line 52](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.35806/DiceCycles.lean#L52).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2612.35806/DiceCycles.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2612.35806/DiceCycles.lean)
- [arXiv:2612.35806v1, Conjecture 11.2](https://arxiv.org/pdf/2612.35806v1#page=19)
