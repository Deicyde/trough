---
declaration: lemma
origin: cited
lean: DeadFly.dead_fly_problem
statement: formalized
---

# Conway's Dead Fly Problem

> Conway's problem asks whether a set meeting every convex region
> of area one in the plane must contain distinct points
> at arbitrarily small distances.
>
> This is the nonexistence formulation of the planar Boshernitzan-Conway
> problem: it asks whether a uniformly discrete Danzer set can be ruled out.
> Uniform discreteness means that the distances between distinct points
> have a common strictly positive lower bound.
>
> Adiceam discusses the corresponding existence question in Section 2.2,
> Problem 9, of his survey. The uniform discreteness condition is stronger
> than the finite density condition in Danzer's original problem.
>
> ## References
>
> * [Conway's problem list, Problem 4](https://oeis.org/A195264/a195264_4.pdf).
> * F. Adiceam,
>   [Around the Danzer Problem and the Construction of Dense Forests](https://arxiv.org/abs/2010.06756),
>   Section 2.2, Problem 9. Published in L'Enseignement Mathematique 68 (2022), 25-60.
> * Y. Solomon and B. Weiss,
>   [Dense forests and Danzer sets](https://doi.org/10.24033/asens.2303),
>   Annales scientifiques de l'Ecole Normale Superieure 49 (2016), 1053-1074.

*Quoted from [FormalConjectures/Other/DeadFly.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/DeadFly.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `DeadFly.dead_fly_problem`

Open: stated without proof.

> If a set of points in the plane contains one point in each convex region of area $1$, then
> must it have pairs of points at arbitrarily small distances?

```lean
lemma dead_fly_problem :
    ∀ S : Set ℝ², MeetsEveryConvexRegion S → ArbitrarilyClosePoints S
```

Category `research open`; AMS [52 Convex and discrete geometry](../../by-subject/part-02/52-convex-and-discrete-geometry/README.md). Declared in [FormalConjectures/Other/DeadFly.lean, line 75](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/DeadFly.lean#L75).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Other/DeadFly.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Other/DeadFly.lean)
- [Conway's problem list, Problem 4](https://oeis.org/A195264/a195264_4.pdf)
