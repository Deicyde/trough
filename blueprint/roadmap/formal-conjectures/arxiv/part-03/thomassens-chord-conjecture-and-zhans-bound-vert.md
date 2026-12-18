---
declaration: theorem
origin: cited
lean: Arxiv.«2402.04572».thomassen_chord_conjecture, Arxiv.«2402.04572».harvey_conjecture, Arxiv.«2402.04572».zhan_conjecture
statement: formalized
---

# Thomassen's chord conjecture and Zhan's bound vertex conjecture

> Thomassen conjectured in 1976 that every longest cycle in a 3-connected graph has a chord. Harvey
> asked the same for 2-connected graphs of minimum degree at least 3, which implies Thomassen's
> conjecture. Zhan proposes a stronger statement about longest paths: in a `k`-connected graph with
> `k ≥ 2`, a longest path between two vertices has `k - 1` internal vertices all of whose neighbors
> lie on the path. For `k = 2` and adjacent endpoints on a longest cycle, this gives Harvey's
> conjecture.
>
> Thomassen proved his conjecture for cubic graphs, and Zhan's conjecture was checked by computer
> for all graphs of order at most `10`.
>
> *Reference:* [A conjecture implying Thomassen's chord conjecture in graph theory](https://arxiv.org/abs/2402.04572)
>
> **A conjecture implying Thomassen's chord conjecture in graph theory**
> by *Xingzhi Zhan*

*Quoted from [FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [cf95275a](https://github.com/google-deepmind/formal-conjectures/tree/cf95275ab9c511809aadb90ee53855a2c9054188), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 3 research or textbook statements: 3 open.

## `Arxiv.«2402.04572».thomassen_chord_conjecture`

Open: stated without proof.

> **Thomassen's chord conjecture** (1976): every longest cycle in a 3-connected graph has a
> chord.

```lean
theorem thomassen_chord_conjecture {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hG : IsKConnected G 3)
    {a : V} (C : G.Walk a a) (hC : C.IsCycle) (hlen : C.length = G.circumference) :
    ∃ e, C.IsChord e
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean, line 48](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean#L48).

## `Arxiv.«2402.04572».harvey_conjecture`

Open: stated without proof.

> **Harvey's conjecture** (2017): every longest cycle in a 2-connected graph with minimum
> degree at least `3` has a chord. It implies Thomassen's chord conjecture.

```lean
theorem harvey_conjecture {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (hG : IsKConnected G 2) (hδ : 3 ≤ G.minDegree)
    {a : V} (C : G.Walk a a) (hC : C.IsCycle) (hlen : C.length = G.circumference) :
    ∃ e, C.IsChord e
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean, line 57](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean#L57).

## `Arxiv.«2402.04572».zhan_conjecture`

Open: stated without proof.

> **Zhan's conjecture**: let `G` be `k`-connected with `k ≥ 2` and let `x ≠ y` be vertices. Every
> longest `(x, y)`-path `P` contains at least `k - 1` internal vertices `v` all of whose neighbors lie
> on `P`. It implies Harvey's conjecture, and hence Thomassen's.

```lean
theorem zhan_conjecture {V : Type*} [Fintype V] [DecidableEq V]
    (G : SimpleGraph V) (k : ℕ) (hk : 2 ≤ k) (hG : IsKConnected G k)
    {x y : V} (hxy : x ≠ y) (P : G.Walk x y) (hP : P.IsPath)
    (hmax : ∀ Q : G.Walk x y, Q.IsPath → Q.length ≤ P.length) :
    k - 1 ≤ {v | v ∈ P.support ∧ v ≠ x ∧ v ≠ y ∧ ∀ w, G.Adj v w → w ∈ P.support}.ncard
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md). Declared in [FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean, line 67](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean#L67).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean at cf95275a](https://github.com/google-deepmind/formal-conjectures/blob/cf95275ab9c511809aadb90ee53855a2c9054188/FormalConjectures/Arxiv/2402.04572/ThomassenChord.lean)
- [A conjecture implying Thomassen's chord conjecture in graph theory](https://arxiv.org/abs/2402.04572)
