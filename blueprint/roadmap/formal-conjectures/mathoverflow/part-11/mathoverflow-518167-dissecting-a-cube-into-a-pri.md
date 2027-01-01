---
declaration: theorem
origin: cited
lean: Mathoverflow518167.mathoverflow_518167
statement: formalized
---

# Mathoverflow 518167: Dissecting a cube into a prime number of congruent convex pieces

> This file asks whether, for every prime $p \geq 5$, every dissection of a cube into $p$ mutually
> congruent convex pieces consists of $p$ parallel slabs. For $p = 3$ the answer is no: three
> half-planes bounded by a body diagonal at angles of $120^\circ$ cut the cube into three congruent
> pieces.
>
> *References:*
> - [mathoverflow/518167](https://mathoverflow.net/questions/518167).
> - [mathoverflow/492841](https://mathoverflow.net/questions/492841).

*Quoted from [FormalConjectures/Mathoverflow/518167.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518167.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow518167.mathoverflow_518167`

Open: stated without proof.

> For every prime $p \geq 5$, must every dissection of a cube into $p$ mutually congruent convex
> pieces be a dissection into parallel slabs?

```lean
theorem mathoverflow_518167 :
    ∀ p : ℕ, p.Prime → 5 ≤ p → ∀ P : Finset (Set Space), P.card = p →
      IsConvexDissection P → MutuallyCongruent P → IsParallelSlabDissection P
```

Category `research open`; AMS [05 Combinatorics](../../by-subject/part-01/05-combinatorics/README.md), [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Mathoverflow/518167.lean, line 66](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518167.lean#L66).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/518167.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/518167.lean)
- [mathoverflow/518167](https://mathoverflow.net/questions/518167)
