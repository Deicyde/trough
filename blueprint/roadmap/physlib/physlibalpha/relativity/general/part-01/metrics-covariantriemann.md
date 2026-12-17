---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.self_first, GeneralRelativity.Metrics.self_last, GeneralRelativity.Metrics.sq_trrt, GeneralRelativity.Metrics.sq_trht, GeneralRelativity.Metrics.sq_trhr, GeneralRelativity.Metrics.sq_trpt, GeneralRelativity.Metrics.sq_trpr, GeneralRelativity.Metrics.sq_trph
statement: formalized
proof: formalized
---

# The index algebra of the covariant Riemann components

The module `PhyslibAlpha.Relativity.General.Metrics.CovariantRiemann`, [PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean): 125 declarations, 124 with a docstring.

> The orientations of the covariant Riemann components of a coordinate metric, and the vanishing of a
> component whose first or second pair repeats an index, stated for the metric alone.

## i. Overview

> The Kretschmann scalar of a chart is the sum over the four covariant indices of a diagonal weight
> times the square of a covariant Riemann component. The nonvanishing components of a static diagonal
> chart are stated in a few orientations, but each of them enters that sum in all the orientations of
> its indices: the algebraic symmetries of the curvature move the indices around and at most change
> the sign, so the square of an oriented component agrees with the square of the stated one.
>
> Those orientations are pure index algebra on `covariantRiemannComp`, independent of the chart, and
> this module records them once for every chart that needs them. The chart folders keep only what is
> genuinely theirs: the closed forms of the components, the vanishing of the components their chart
> specific Christoffel symbols force, and the Kretschmann sum itself.
>
> The four directions of the spacetime are written `idxT`, `idxR`, `idxH` and `idxP` below.

## ii. Key results

> - `Metrics.sq_trrt` and its siblings : the square of a covariant component in an orientation related
>   to the stated one by the algebraic symmetries of the curvature, for the 123 orientations that the
>   static diagonal charts use.
> - `Metrics.self_first`, `Metrics.self_last` : a covariant component whose first or second pair
>   repeats an index vanishes.

## iv. References

> * R. M. Wald, *General Relativity* (1984), Ch. 3 (Sec. 3.2). [ref: wald\_1984\_general\_relativity]

## A. Orientations of the covariant components

> Each square is the square of a component in another orientation: the symmetries move the indices and
> change at most the sign, which the square forgets.
>
> Every lemma of this section names its two orientations by the four directions in the order of their
> indices, so `sq_trrt` relates `(t, r, r, t)` to `(t, r, t, r)`, and each proof is one or two
> applications of the symmetries: antisymmetry within a pair, or symmetry between the two pairs. The
> docstring of each lemma repeats this for the orientations it uses, so the names can be read as a
> table.

**`GeneralRelativity.Metrics.self_first`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L80).

```lean
lemma self_first (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x)
    (ρ μ ν : Fin 1 ⊕ Fin 3) : C.covariantRiemannComp x ρ ρ μ ν = 0
```

**`GeneralRelativity.Metrics.self_last`**, a lemma, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L88).

> A covariant component whose second pair repeats an index vanishes: antisymmetry of the pair.

```lean
lemma self_last (C : CoordinateMetric 3) (x : SpaceTime 3) (ρ σ μ : Fin 1 ⊕ Fin 3) :
    C.covariantRiemannComp x ρ σ μ μ = 0
```

**`GeneralRelativity.Metrics.sq_trrt`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L94).

> `(t, r, r, t)` and `(t, r, t, r)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_trrt (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxR idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxR ^ 2
```

**`GeneralRelativity.Metrics.sq_trht`**, a lemma, [line 101](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L101).

> `(t, r, h, t)` and `(t, r, t, h)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_trht (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxR idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_trhr`**, a lemma, [line 108](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L108).

> `(t, r, h, r)` and `(t, r, r, h)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_trhr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxR idxH idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_trpt`**, a lemma, [line 115](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L115).

> `(t, r, p, t)` and `(t, r, t, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_trpt (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxR idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_trpr`**, a lemma, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L122).

> `(t, r, p, r)` and `(t, r, r, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_trpr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxR idxP idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_trph`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L129).

> `(t, r, p, h)` and `(t, r, h, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_trph (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxR idxP idxH ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_thtr`**, a lemma, [line 136](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L136).

> `(t, h, t, r)` and `(t, r, t, h)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_thtr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxT idxH idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_thrt`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L145).

> `(t, h, r, t)` and `(t, r, t, h)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_thrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxT idxH idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_thht`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L155).

> `(t, h, h, t)` and `(t, h, t, h)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_thht (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxH idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_thhr`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L162).

> `(t, h, h, r)` and `(t, h, r, h)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_thhr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxH idxH idxR ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_thpt`**, a lemma, [line 169](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L169).

> `(t, h, p, t)` and `(t, h, t, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_thpt (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxH idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_thpr`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L176).

> `(t, h, p, r)` and `(t, h, r, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_thpr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxH idxP idxR ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_thph`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L183).

> `(t, h, p, h)` and `(t, h, h, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_thph (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxH idxP idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tptr`**, a lemma, [line 190](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L190).

> `(t, p, t, r)` and `(t, r, t, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_tptr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxT idxP idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tpth`**, a lemma, [line 198](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L198).

> `(t, p, t, h)` and `(t, h, t, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_tpth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxT idxP idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tprt`**, a lemma, [line 207](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L207).

> `(t, p, r, t)` and `(t, r, t, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_tprt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxT idxP idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tpht`**, a lemma, [line 218](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L218).

> `(t, p, h, t)` and `(t, h, t, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_tpht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxT idxP idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tphr`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L228).

> `(t, p, h, r)` and `(t, p, r, h)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_tphr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxP idxH idxR ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_tppt`**, a lemma, [line 235](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L235).

> `(t, p, p, t)` and `(t, p, t, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_tppt (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxP idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tppr`**, a lemma, [line 242](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L242).

> `(t, p, p, r)` and `(t, p, r, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_tppr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxP idxP idxR ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_tpph`**, a lemma, [line 249](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L249).

> `(t, p, p, h)` and `(t, p, h, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_tpph (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxT idxP idxP idxH ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rttr`**, a lemma, [line 256](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L256).

> `(r, t, t, r)` and `(t, r, t, r)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_rttr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxR ^ 2
```

**`GeneralRelativity.Metrics.sq_rtth`**, a lemma, [line 265](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L265).

> `(r, t, t, h)` and `(t, r, t, h)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_rtth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rttp`**, a lemma, [line 274](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L274).

> `(r, t, t, p)` and `(t, r, t, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_rttp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rtrt`**, a lemma, [line 284](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L284).

> `(r, t, r, t)` and `(t, r, t, r)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_rtrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxR ^ 2
```

**`GeneralRelativity.Metrics.sq_rtrh`**, a lemma, [line 294](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L294).

> `(r, t, r, h)` and `(t, r, r, h)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_rtrh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxR idxH ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rtrp`**, a lemma, [line 303](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L303).

> `(r, t, r, p)` and `(t, r, r, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_rtrp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxR idxP ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rtht`**, a lemma, [line 313](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L313).

> `(r, t, h, t)` and `(t, r, t, h)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_rtht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rthr`**, a lemma, [line 324](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L324).

> `(r, t, h, r)` and `(t, r, r, h)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_rthr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxH idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rthp`**, a lemma, [line 334](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L334).

> `(r, t, h, p)` and `(t, r, h, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_rthp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxH idxP ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rtpt`**, a lemma, [line 344](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L344).

> `(r, t, p, t)` and `(t, r, t, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_rtpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rtpr`**, a lemma, [line 355](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L355).

> `(r, t, p, r)` and `(t, r, r, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_rtpr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxP idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rtph`**, a lemma, [line 366](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L366).

> `(r, t, p, h)` and `(t, r, h, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_rtph (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxT idxP idxH ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rhtr`**, a lemma, [line 376](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L376).

> `(r, h, t, r)` and `(t, r, r, h)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rhtr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxH idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhth`**, a lemma, [line 384](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L384).

> `(r, h, t, h)` and `(t, h, r, h)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rhth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxH idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhtp`**, a lemma, [line 392](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L392).

> `(r, h, t, p)` and `(t, p, r, h)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rhtp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxH idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhrt`**, a lemma, [line 401](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L401).

> `(r, h, r, t)` and `(t, r, r, h)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rhrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxH idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhht`**, a lemma, [line 412](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L412).

> `(r, h, h, t)` and `(t, h, r, h)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rhht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxH idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhhr`**, a lemma, [line 422](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L422).

> `(r, h, h, r)` and `(r, h, r, h)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_rhhr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxR idxH idxH idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhpt`**, a lemma, [line 430](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L430).

> `(r, h, p, t)` and `(t, p, r, h)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rhpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxH idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_rhpr`**, a lemma, [line 440](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L440).

> `(r, h, p, r)` and `(r, h, r, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_rhpr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxR idxH idxP idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rhph`**, a lemma, [line 447](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L447).

> `(r, h, p, h)` and `(r, h, h, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_rhph (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxR idxH idxP idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rptr`**, a lemma, [line 454](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L454).

> `(r, p, t, r)` and `(t, r, r, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rptr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rpth`**, a lemma, [line 462](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L462).

> `(r, p, t, h)` and `(t, h, r, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rpth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rptp`**, a lemma, [line 470](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L470).

> `(r, p, t, p)` and `(t, p, r, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rptp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rprt`**, a lemma, [line 479](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L479).

> `(r, p, r, t)` and `(t, r, r, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rprt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rprh`**, a lemma, [line 489](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L489).

> `(r, p, r, h)` and `(r, h, r, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_rprh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxR idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rpht`**, a lemma, [line 498](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L498).

> `(r, p, h, t)` and `(t, h, r, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rpht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rphr`**, a lemma, [line 509](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L509).

> `(r, p, h, r)` and `(r, h, r, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rphr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxH idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rppt`**, a lemma, [line 520](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L520).

> `(r, p, p, t)` and `(t, p, r, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_rppt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxR idxP idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rppr`**, a lemma, [line 530](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L530).

> `(r, p, p, r)` and `(r, p, r, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_rppr (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxR idxP idxP idxR ^ 2 =
      C.covariantRiemannComp x idxR idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_rpph`**, a lemma, [line 537](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L537).

> `(r, p, p, h)` and `(r, p, h, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_rpph (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxR idxP idxP idxH ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_httr`**, a lemma, [line 545](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L545).

> `(h, t, t, r)` and `(t, r, t, h)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_httr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_htth`**, a lemma, [line 555](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L555).

> `(h, t, t, h)` and `(t, h, t, h)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_htth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_http`**, a lemma, [line 564](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L564).

> `(h, t, t, p)` and `(t, h, t, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_http (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_htrt`**, a lemma, [line 575](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L575).

> `(h, t, r, t)` and `(t, r, t, h)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_htrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_htrh`**, a lemma, [line 586](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L586).

> `(h, t, r, h)` and `(t, h, r, h)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_htrh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxR idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_htrp`**, a lemma, [line 595](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L595).

> `(h, t, r, p)` and `(t, h, r, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_htrp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxR idxP ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_htht`**, a lemma, [line 605](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L605).

> `(h, t, h, t)` and `(t, h, t, h)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_htht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hthr`**, a lemma, [line 616](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L616).

> `(h, t, h, r)` and `(t, h, r, h)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_hthr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxH idxR ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hthp`**, a lemma, [line 626](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L626).

> `(h, t, h, p)` and `(t, h, h, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_hthp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxH idxP ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_htpt`**, a lemma, [line 636](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L636).

> `(h, t, p, t)` and `(t, h, t, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_htpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_htpr`**, a lemma, [line 647](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L647).

> `(h, t, p, r)` and `(t, h, r, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_htpr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxP idxR ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_htph`**, a lemma, [line 658](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L658).

> `(h, t, p, h)` and `(t, h, h, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_htph (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxT idxP idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hrtr`**, a lemma, [line 669](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L669).

> `(h, r, t, r)` and `(t, r, r, h)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_hrtr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrth`**, a lemma, [line 680](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L680).

> `(h, r, t, h)` and `(t, h, r, h)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_hrth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrtp`**, a lemma, [line 691](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L691).

> `(h, r, t, p)` and `(t, p, r, h)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_hrtp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrrt`**, a lemma, [line 703](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L703).

> `(h, r, r, t)` and `(t, r, r, h)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_hrrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrrh`**, a lemma, [line 714](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L714).

> `(h, r, r, h)` and `(r, h, r, h)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_hrrh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxR idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrrp`**, a lemma, [line 723](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L723).

> `(h, r, r, p)` and `(r, h, r, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_hrrp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxR idxP ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hrht`**, a lemma, [line 734](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L734).

> `(h, r, h, t)` and `(t, h, r, h)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_hrht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrhr`**, a lemma, [line 746](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L746).

> `(h, r, h, r)` and `(r, h, r, h)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_hrhr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxH idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrhp`**, a lemma, [line 756](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L756).

> `(h, r, h, p)` and `(r, h, h, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_hrhp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxH idxP ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hrpt`**, a lemma, [line 767](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L767).

> `(h, r, p, t)` and `(t, p, r, h)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_hrpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_hrpr`**, a lemma, [line 779](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L779).

> `(h, r, p, r)` and `(r, h, r, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_hrpr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxP idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hrph`**, a lemma, [line 790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L790).

> `(h, r, p, h)` and `(r, h, h, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_hrph (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxR idxP idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hptr`**, a lemma, [line 800](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L800).

> `(h, p, t, r)` and `(t, r, h, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_hptr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hpth`**, a lemma, [line 808](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L808).

> `(h, p, t, h)` and `(t, h, h, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_hpth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hptp`**, a lemma, [line 816](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L816).

> `(h, p, t, p)` and `(t, p, h, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_hptp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hprt`**, a lemma, [line 825](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L825).

> `(h, p, r, t)` and `(t, r, h, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_hprt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hprh`**, a lemma, [line 835](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L835).

> `(h, p, r, h)` and `(r, h, h, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_hprh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxR idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hprp`**, a lemma, [line 843](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L843).

> `(h, p, r, p)` and `(r, p, h, p)` have equal squares: symmetry between the two pairs.

```lean
lemma sq_hprp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxR idxP ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hpht`**, a lemma, [line 852](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L852).

> `(h, p, h, t)` and `(t, h, h, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_hpht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hphr`**, a lemma, [line 863](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L863).

> `(h, p, h, r)` and `(r, h, h, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_hphr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxH idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hppt`**, a lemma, [line 874](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L874).

> `(h, p, p, t)` and `(t, p, h, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_hppt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hppr`**, a lemma, [line 885](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L885).

> `(h, p, p, r)` and `(r, p, h, p)` have equal squares:
> antisymmetry in the last pair, then symmetry between the two pairs.

```lean
lemma sq_hppr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxH idxP idxP idxR ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_hpph`**, a lemma, [line 895](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L895).

> `(h, p, p, h)` and `(h, p, h, p)` have equal squares: antisymmetry in the last pair.

```lean
lemma sq_hpph (C : CoordinateMetric 3) (x : SpaceTime 3) :
    C.covariantRiemannComp x idxH idxP idxP idxH ^ 2 =
      C.covariantRiemannComp x idxH idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_pttr`**, a lemma, [line 903](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L903).

> `(p, t, t, r)` and `(t, r, t, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_pttr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptth`**, a lemma, [line 914](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L914).

> `(p, t, t, h)` and `(t, h, t, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_ptth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_pttp`**, a lemma, [line 924](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L924).

> `(p, t, t, p)` and `(t, p, t, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_pttp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptrt`**, a lemma, [line 935](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L935).

> `(p, t, r, t)` and `(t, r, t, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_ptrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptrh`**, a lemma, [line 946](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L946).

> `(p, t, r, h)` and `(t, p, r, h)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_ptrh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxR idxH ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_ptrp`**, a lemma, [line 955](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L955).

> `(p, t, r, p)` and `(t, p, r, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_ptrp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxR idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptht`**, a lemma, [line 966](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L966).

> `(p, t, h, t)` and `(t, h, t, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_ptht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_pthr`**, a lemma, [line 978](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L978).

> `(p, t, h, r)` and `(t, p, r, h)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_pthr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxH idxR ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxH ^ 2
```

**`GeneralRelativity.Metrics.sq_pthp`**, a lemma, [line 988](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L988).

> `(p, t, h, p)` and `(t, p, h, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_pthp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxH idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptpt`**, a lemma, [line 998](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L998).

> `(p, t, p, t)` and `(t, p, t, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_ptpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxT idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptpr`**, a lemma, [line 1009](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1009).

> `(p, t, p, r)` and `(t, p, r, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_ptpr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxP idxR ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_ptph`**, a lemma, [line 1020](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1020).

> `(p, t, p, h)` and `(t, p, h, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_ptph (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxT idxP idxH ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prtr`**, a lemma, [line 1031](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1031).

> `(p, r, t, r)` and `(t, r, r, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_prtr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prth`**, a lemma, [line 1042](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1042).

> `(p, r, t, h)` and `(t, h, r, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_prth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prtp`**, a lemma, [line 1053](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1053).

> `(p, r, t, p)` and `(t, p, r, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_prtp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prrt`**, a lemma, [line 1065](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1065).

> `(p, r, r, t)` and `(t, r, r, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_prrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prrh`**, a lemma, [line 1077](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1077).

> `(p, r, r, h)` and `(r, h, r, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_prrh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxR idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prrp`**, a lemma, [line 1087](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1087).

> `(p, r, r, p)` and `(r, p, r, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_prrp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxR idxP ^ 2 =
      C.covariantRiemannComp x idxR idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prht`**, a lemma, [line 1098](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1098).

> `(p, r, h, t)` and `(t, h, r, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_prht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prhr`**, a lemma, [line 1111](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1111).

> `(p, r, h, r)` and `(r, h, r, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_prhr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxH idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prhp`**, a lemma, [line 1122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1122).

> `(p, r, h, p)` and `(r, p, h, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_prhp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxH idxP ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prpt`**, a lemma, [line 1133](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1133).

> `(p, r, p, t)` and `(t, p, r, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_prpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prpr`**, a lemma, [line 1145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1145).

> `(p, r, p, r)` and `(r, p, r, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_prpr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxP idxR ^ 2 =
      C.covariantRiemannComp x idxR idxP idxR idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_prph`**, a lemma, [line 1156](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1156).

> `(p, r, p, h)` and `(r, p, h, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_prph (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxR idxP idxH ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phtr`**, a lemma, [line 1167](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1167).

> `(p, h, t, r)` and `(t, r, h, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_phtr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxT idxR ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phth`**, a lemma, [line 1178](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1178).

> `(p, h, t, h)` and `(t, h, h, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_phth (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxT idxH ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phtp`**, a lemma, [line 1189](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1189).

> `(p, h, t, p)` and `(t, p, h, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_phtp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxT idxP ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phrt`**, a lemma, [line 1201](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1201).

> `(p, h, r, t)` and `(t, r, h, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_phrt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxR idxT ^ 2 =
      C.covariantRiemannComp x idxT idxR idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phrh`**, a lemma, [line 1213](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1213).

> `(p, h, r, h)` and `(r, h, h, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_phrh (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxR idxH ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phrp`**, a lemma, [line 1224](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1224).

> `(p, h, r, p)` and `(r, p, h, p)` have equal squares:
> antisymmetry in the first pair, then symmetry between the two pairs.

```lean
lemma sq_phrp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxR idxP ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phht`**, a lemma, [line 1236](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1236).

> `(p, h, h, t)` and `(t, h, h, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_phht (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxH idxT ^ 2 =
      C.covariantRiemannComp x idxT idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phhr`**, a lemma, [line 1249](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1249).

> `(p, h, h, r)` and `(r, h, h, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_phhr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxH idxR ^ 2 =
      C.covariantRiemannComp x idxR idxH idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phhp`**, a lemma, [line 1260](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1260).

> `(p, h, h, p)` and `(h, p, h, p)` have equal squares: antisymmetry in the first pair.

```lean
lemma sq_phhp (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxH idxP ^ 2 =
      C.covariantRiemannComp x idxH idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phpt`**, a lemma, [line 1271](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1271).

> `(p, h, p, t)` and `(t, p, h, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_phpt (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxP idxT ^ 2 =
      C.covariantRiemannComp x idxT idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phpr`**, a lemma, [line 1284](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1284).

> `(p, h, p, r)` and `(r, p, h, p)` have equal squares:
> antisymmetry in the first pair, then in the last pair, then
> symmetry between the two pairs.

```lean
lemma sq_phpr (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxP idxR ^ 2 =
      C.covariantRiemannComp x idxR idxP idxH idxP ^ 2
```

**`GeneralRelativity.Metrics.sq_phph`**, a lemma, [line 1296](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean#L1296).

> `(p, h, p, h)` and `(h, p, h, p)` have equal squares:
> antisymmetry in the first pair, then antisymmetry in the last pair.

```lean
lemma sq_phph (C : CoordinateMetric 3) (x : SpaceTime 3)
    (hdom : C.domain ∈ nhds x)
    (hgC2 : ∀ i j, ContDiffAt ℝ 2 (fun y => C.gComp y i j) x) :
    C.covariantRiemannComp x idxP idxH idxP idxH ^ 2 =
      C.covariantRiemannComp x idxH idxP idxH idxP ^ 2
```

## Depends on

- [Covariant coordinate Riemann curvature](coordinatemetric-covariantriemann.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/CovariantRiemann.lean)
