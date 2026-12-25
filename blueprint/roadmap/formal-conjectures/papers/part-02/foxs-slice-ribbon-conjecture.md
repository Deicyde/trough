---
declaration: theorem
origin: cited
lean: FoxSliceRibbonConjecture.fox_slice_ribbon_conjecture
statement: formalized
---

# Fox's slice-ribbon conjecture

> Fox asked whether every smoothly slice knot in $S^3$ is a ribbon knot. A knot is smoothly slice
> when it bounds a smooth properly embedded disk in the $4$-ball. It is ribbon when it bounds such a
> disk on which the squared radial function is Morse and has no interior local maximum. Every ribbon
> knot is smoothly slice. The converse is open.
>
> *References:*
> * R. H. Fox, *Some problems in knot theory*, Topology of 3-manifolds and related topics,
>   Prentice-Hall (1962), 168–176, Problem 25.
> * C. McA. Gordon, *Ribbon concordance of knots in the $3$-sphere*, Math. Ann. **257** (1981),
>   157–170.
> * R. E. Gompf and A. I. Stipsicz, *4-Manifolds and Kirby Calculus*, Graduate Studies in
>   Mathematics **20**, American Mathematical Society (1999).

*Quoted from [FormalConjectures/Paper/FoxSliceRibbonConjecture.lean](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/FoxSliceRibbonConjecture.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [b6fe7d85](https://github.com/google-deepmind/formal-conjectures/tree/b6fe7d859c0423d83266ac31f855021101e0bb55), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open. It also has 4 test statements and 11 API statements, counted here but not shown.

## `FoxSliceRibbonConjecture.fox_slice_ribbon_conjecture`

Open: stated without proof.

> **Fox's slice-ribbon conjecture.**
>
> Every smoothly slice knot in $S^3$ is ribbon.

```lean
theorem fox_slice_ribbon_conjecture (K : SmoothKnot) (hK : IsSmoothlySlice K) : IsRibbon K
```

Category `research open`; AMS [57 Manifolds and cell complexes](../../by-subject/part-02/57-manifolds-and-cell-complexes/README.md). Declared in [FormalConjectures/Paper/FoxSliceRibbonConjecture.lean, line 116](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/FoxSliceRibbonConjecture.lean#L116).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Paper/FoxSliceRibbonConjecture.lean at b6fe7d85](https://github.com/google-deepmind/formal-conjectures/blob/b6fe7d859c0423d83266ac31f855021101e0bb55/FormalConjectures/Paper/FoxSliceRibbonConjecture.lean)
