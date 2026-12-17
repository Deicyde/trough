---
declaration: module
origin: cited
lean: GeneralRelativity.Metrics.Linearized.PlaneWave, GeneralRelativity.Metrics.Linearized.PlaneWave.phase, GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation, GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_xx, GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_yy, GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_xy, GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_yx, GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_of_propagation
statement: formalized
proof: formalized
---

# Plane gravitational waves

The module `PhyslibAlpha.Relativity.General.Metrics.Linearized.PlaneWave`, [PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean): 9 declarations, 9 with a docstring.

> A plane gravitational wave travelling along the `+z` axis, in the transverse-traceless gauge.

## i. Overview

> In the transverse-traceless (TT) gauge a plane gravitational wave travelling along `+z` excites
> only the two transverse directions: the `+` polarization with `h_{xx} = -h_{yy}` and the `×`
> polarization with `h_{xy} = h_{yx}`, each modulated by a profile `f(t - z)` of the wave phase. No
> component carrying a `z` index is excited (transversality) and the `xx` and `yy` components cancel
> (tracelessness), so the wave carries the two helicity states of a massless spin-`2` field. The
> module packages the wave as a `PlaneWave` and records its components.

## ii. Key results

> - `PlaneWave` : the two polarization amplitudes and the profile of a plane wave.
> - `PlaneWave.perturbation` : the metric perturbation of the wave.
> - `PlaneWave.phase` : the wave phase `f(t - z)` at a point.
> - `PlaneWave.perturbation_hComp_xx`, `PlaneWave.perturbation_hComp_yy`,
>   `PlaneWave.perturbation_hComp_xy`, `PlaneWave.perturbation_hComp_yx` : the excited components.
> - `PlaneWave.perturbation_hComp_of_propagation` : transversality, no component along `z`.
> - `PlaneWave.perturbation_hComp_add_trace` : tracelessness, `h_{xx} + h_{yy} = 0`.

## iv. References

> * C. W. Misner, K. S. Thorne, and J. A. Wheeler, *Gravitation* (1973), Ch. 35.
>   [ref: mtw\_1973\_gravitation]
> * R. M. Wald, *General Relativity* (1984), Ch. 4 (Sec. 4.4). [ref: wald\_1984\_general\_relativity]
> * S. M. Carroll, *Lecture Notes on General Relativity* (1997), Ch. 6
>   (https://arxiv.org/pdf/gr-qc/9712019#page=144). [ref: Carroll1997]

## A. Plane gravitational waves

> A wave travelling along `z` with only the `xx`, `yy` (`+` polarization) and `xy` (`×`
> polarization) components excited is transverse, since no component along `z` is turned on, and
> traceless, since the `xx` and `yy` components cancel.

**`GeneralRelativity.Metrics.Linearized.PlaneWave`**, a structure, [line 73](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L73).

> A plane gravitational wave travelling along the `+z` direction, described by the amplitudes of
> its `+` and `×` polarizations and its profile along the direction of propagation.

```lean
structure PlaneWave where
  /-- Amplitude of the `+` polarization, `h_{xx} = h₊ f`. -/
  hPlus : ℝ
  /-- Amplitude of the `×` polarization, `h_{xy} = h_× f`. -/
  hCross : ℝ
  /-- Profile `f` of the wave along the direction of propagation. -/
  profile : ℝ → ℝ
```

### A.1. The wave, its profile and its perturbation

> The phase `f(t - z)` is the only place the coordinates enter, so every excited component of the
> perturbation is a polarization amplitude times the phase.

**`GeneralRelativity.Metrics.Linearized.PlaneWave.phase`**, a def, [line 94](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L94).

> The wave phase `f(t - z)` at the point `x`, `t` being the time and `z` the propagation
> coordinate of `x`.

```lean
def phase (W : PlaneWave) (x : SpaceTime 3) : ℝ
```

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation`**, a def, [line 99](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L99).

> The metric perturbation of a plane wave: `h_{xx} = -h_{yy} = h₊ f`, `h_{xy} = h_{yx} = h_× f`,
> and every other component zero.

```lean
noncomputable def perturbation (W : PlaneWave) : MetricPerturbation 3
```

### A.2. Components, transversality and tracelessness

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_xx`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L119).

> The `+` polarization component: `h_{xx} = h₊ f`.

```lean
lemma perturbation_hComp_xx (W : PlaneWave) (x : SpaceTime 3) :
    W.perturbation.hComp x (Sum.inr 0) (Sum.inr 0) = W.hPlus * W.phase x
```

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_yy`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L125).

> The `yy` component: `h_{yy} = -h₊ f`.

```lean
lemma perturbation_hComp_yy (W : PlaneWave) (x : SpaceTime 3) :
    W.perturbation.hComp x (Sum.inr 1) (Sum.inr 1) = -(W.hPlus * W.phase x)
```

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_xy`**, a lemma, [line 131](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L131).

> The `×` polarization component: `h_{xy} = h_× f`.

```lean
lemma perturbation_hComp_xy (W : PlaneWave) (x : SpaceTime 3) :
    W.perturbation.hComp x (Sum.inr 0) (Sum.inr 1) = W.hCross * W.phase x
```

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_yx`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L137).

> The `yx` component: `h_{yx} = h_× f`.

```lean
lemma perturbation_hComp_yx (W : PlaneWave) (x : SpaceTime 3) :
    W.perturbation.hComp x (Sum.inr 1) (Sum.inr 0) = W.hCross * W.phase x
```

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_of_propagation`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L143).

> A plane wave is transverse: every component carrying the propagation direction vanishes.

```lean
lemma perturbation_hComp_of_propagation (W : PlaneWave) (x : SpaceTime 3)
    {i j : Fin 1 ⊕ Fin 3} (hi : i = Sum.inr 2 ∨ j = Sum.inr 2) :
    W.perturbation.hComp x i j = 0
```

**`GeneralRelativity.Metrics.Linearized.PlaneWave.perturbation_hComp_add_trace`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean#L150).

> A plane wave is traceless in its transverse plane: `h_{xx} + h_{yy} = 0`.

```lean
lemma perturbation_hComp_add_trace (W : PlaneWave) (x : SpaceTime 3) :
    W.perturbation.hComp x (Sum.inr 0) (Sum.inr 0) +
      W.perturbation.hComp x (Sum.inr 1) (Sum.inr 1) = 0
```

## Depends on

- [Linearized metric perturbations](metrics-linearized-basic.md)

## Sources

- [PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/Relativity/General/Metrics/Linearized/PlaneWave.lean)
