---
declaration: module
origin: cited
lean: GraphDivergence.discreteDivergence, GraphDivergence.sum_link_mul_difference
statement: formalized
proof: formalized
---

# The divergence of a link field on a finite graph

The module `PhyslibAlpha.Mathematics.GraphDivergence`, [PhyslibAlpha/Mathematics/GraphDivergence.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GraphDivergence.lean): 2 declarations, 2 with a docstring.

> The discrete divergence of a field on the links of a finite graph, and the summation by parts
> formula that pairs it with a site field.

## i. Overview

> A finite graph with site set `V` and link set `E` is given by the two endpoint maps `a, b : E → V`,
> thought of as the tail and head of each link; a link field is a function `E → ℝ` and a site field a
> function `V → ℝ`. The divergence at a site is the sum of the incoming links minus the sum of the
> outgoing links. Summation by parts says that pairing a difference of a site field along the links
> with a link field equals pairing the site field with the divergence of the link field. This is the
> algebraic ingredient of every discrete variational derivation on a graph. The graph action that
> motivates it is a discretization of the AQUAL Lagrangian, whose continuum form and field equation
> are given in [ref: Bekenstein2004], §II.1, Eqs. (2)–(3).

## ii. Key results

> - `GraphDivergence.discreteDivergence` : the divergence of a link field at a site.
> - `GraphDivergence.sum_link_mul_difference` : summation by parts on a finite graph.

## iv. References

> * J. D. Bekenstein, *Relativistic Gravitation Theory for the Modified Newtonian Dynamics
>   Paradigm* (2004), §II.1, Eqs. (2)–(3): the continuum AQUAL Lagrangian and field equation whose
>   discretization on a graph motivates the graph action. [ref: Bekenstein2004]

## A. The divergence and summation by parts

**`GraphDivergence.discreteDivergence`**, a def, [line 58](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GraphDivergence.lean#L58).

> The divergence of a link field: the sum of the incoming links minus the sum of
> the outgoing links at a site.

```lean
noncomputable def discreteDivergence (a b : E → V) (d : E → ℝ) (x : V) : ℝ
```

**`GraphDivergence.sum_link_mul_difference`**, a lemma, [line 63](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GraphDivergence.lean#L63).

> Summation by parts on a finite graph: the link pairing of a difference with
> a link field equals the site pairing of the field with the divergence.

```lean
lemma sum_link_mul_difference (a b : E → V) (d : E → ℝ) (v : V → ℝ) :
    (∑ e : E, d e * (v (b e) - v (a e)))
      = ∑ x : V, v x * discreteDivergence a b d x
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/GraphDivergence.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GraphDivergence.lean)
