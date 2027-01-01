---
declaration: theorem
origin: cited
lean: Kourovka.«12.58a».kourovka_12_58a
statement: formalized
---

# Conjecture 12.58(a)

> by A. A. Makhnëv
>
> *Reference:* [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52), Problem 12.58(a).

*Quoted from [FormalConjectures/Kourovka/12_58a.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_58a.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Kourovka.«12.58a».kourovka_12_58a`

Open: stated without proof.

> A generalized quadrangle $GQ(s,t)$ with parameters $s,t$ is by definition an incidence system
> consisting of points and lines in which every line consists of $s+1$ points, every two different
> lines have at most one common point, each point belongs to $t+1$ lines, and for any point $a$ not
> lying on a line $L$ there is a unique line containing $a$ and intersecting $L$. Does $GQ(4,11)$
> exist?

```lean
theorem kourovka_12_58a :
    ∃ (P L : Type) (inc : P → L → Prop), IsGeneralizedQuadrangle inc 4 11
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [20 Group theory and generalizations](../../by-subject/part-01/20-group-theory-and-generalizations/README.md), [51 Geometry](../../by-subject/part-02/51-geometry/README.md). Declared in [FormalConjectures/Kourovka/12_58a.lean, line 53](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_58a.lean#L53).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Kourovka/12_58a.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Kourovka/12_58a.lean)
- [The Kourovka Notebook](https://arxiv.org/abs/1401.0300v52)
