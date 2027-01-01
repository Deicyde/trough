---
declaration: theorem
origin: cited
lean: Arxiv.«2205.12017».weak_sequenceable
statement: formalized
---

# Weak sequenceability in cyclic groups

> *Reference:* [arXiv:2205.12017](https://arxiv.org/abs/2205.12017)
> **Weak sequenceability in cyclic groups**
> by *Simone Costa, Stefano Della Fiore*

*Quoted from [FormalConjectures/Arxiv/2205.12017/WeakSequenceability.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.12017/WeakSequenceability.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Arxiv.«2205.12017».weak_sequenceable`

Open: stated without proof.

> **Conjecture 1.5.** Every abelian group is strongly $t$-weak sequenceable: for every positive
> integer $t$, every finite subset $A$ of $G \setminus \{0\}$ with $|A| > t$ is $t$-weak sequenceable.
>
> This is the weak analogue of the conjecture of Alspach and Liversidge that every abelian group is
> strongly sequenceable. The paper proves it for $G = \mathbb{Z}/p\mathbb{Z}$ with $p$ prime and
> $t < 7$.

```lean
theorem weak_sequenceable (t : ℕ) (ht : 0 < t) (A : Finset G) (h0 : 0 ∉ A) (hk : t < A.card) :
    IsWeakSequenceable t A
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md). Declared in [FormalConjectures/Arxiv/2205.12017/WeakSequenceability.lean, line 54](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.12017/WeakSequenceability.lean#L54).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2205.12017/WeakSequenceability.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Arxiv/2205.12017/WeakSequenceability.lean)
- [arXiv:2205.12017](https://arxiv.org/abs/2205.12017)
