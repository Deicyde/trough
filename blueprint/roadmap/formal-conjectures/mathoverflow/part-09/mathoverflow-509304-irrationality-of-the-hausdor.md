---
declaration: theorem
origin: cited
lean: Mathoverflow509304.mathoverflow_509304
statement: formalized
---

# Mathoverflow 509304: Irrationality of the Hausdorff dimension of the Apollonian gasket

> The Apollonian gasket is obtained by starting with mutually tangent circles and repeatedly
> filling the gaps with circles tangent to three existing circles. Its Hausdorff dimension is
> approximately $1.3056867$. Any two Apollonian gaskets are related by a Möbius transformation,
> and they have the same Hausdorff dimension.
>
> We construct the gasket from the integral Descartes quadruple with signed curvatures
> $(-1, 2, 2, 3)$. A Descartes reflection replaces one circle of a quadruple by the other circle
> tangent to the remaining three. Both the signed curvature $k$ and the product $kc$ of the signed
> curvature with the center $c$ transform by the same linear rule.
>
> *References:*
> - [mathoverflow/509304](https://mathoverflow.net/questions/509304).
> - [Wikipedia, Apollonian gasket](https://en.wikipedia.org/wiki/Apollonian_gasket).
> - Asked by [*Stephen McKean*](https://mathoverflow.net/users/146401/stephen-mckean).

*Quoted from [FormalConjectures/Mathoverflow/509304.lean](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509304.lean) in [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) (Google DeepMind) at commit [df4a6158](https://github.com/google-deepmind/formal-conjectures/tree/df4a61587f72e639ee1272640a60f3de749c0c66), Apache-2.0, as are the docstrings and Lean statements below.*

The file states 1 research or textbook statement: 1 open.

## `Mathoverflow509304.mathoverflow_509304`

Open: stated without proof.

> Is the Hausdorff dimension of the Apollonian gasket irrational?

```lean
theorem mathoverflow_509304 :
    ∃ d : ℝ, dimH gasket = ENNReal.ofReal d ∧ Irrational d
```

Category `research open`; AMS [11 Number theory](../../by-subject/part-01/11-number-theory/README.md), [28 Measure and integration](../../by-subject/part-01/28-measure-and-integration/README.md). Declared in [FormalConjectures/Mathoverflow/509304.lean, line 72](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509304.lean#L72).

## Depends on

No dependencies are recorded: this chapter reads Formal Conjectures' source text without running Lean, which edges between statements need.

## Sources

- [FormalConjectures/Mathoverflow/509304.lean at df4a6158](https://github.com/google-deepmind/formal-conjectures/blob/df4a61587f72e639ee1272640a60f3de749c0c66/FormalConjectures/Mathoverflow/509304.lean)
- [mathoverflow/509304](https://mathoverflow.net/questions/509304)
