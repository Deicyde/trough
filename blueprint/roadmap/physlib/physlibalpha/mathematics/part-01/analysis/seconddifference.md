---
declaration: module
origin: cited
lean: GeneralRelativity.secondDifference, GeneralRelativity.secondDifference_tendsto_of_tendsto_site, GeneralRelativity.secondDifference_tendsto
statement: formalized
proof: formalized
---

# The symmetric second difference

The module `PhyslibAlpha.Mathematics.Analysis.SecondDifference`, [PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean): 3 declarations, 3 with a docstring; 2 private, not shown.

> The symmetric second difference of a real profile, and its Taylor limits: at a fixed centre for
> `C^2` profiles, and along refinements whose sampled sites move.

## i. Overview

> The symmetric second difference `(φ (x + h) - 2 φ x + φ (x - h)) / h^2` is the standard finite
> difference approximation of the second derivative. For a `C^2` profile it tends to the second
> derivative at the centre as the step tends to zero, and the same limit holds along any family of
> centres tending to the centre with steps tending to zero, with no relation between the rate of the
> centre and the spacing. The general statement takes an arbitrary centre family `xk` tending to `x`,
> and the proof applies the Lagrange remainder form of Taylor's theorem at each moving centre and
> uses continuity of the second derivative. The fixed-centre statement is the constant-centre case.
>
> These statements are pure analysis; the sampled residual of the AQUAL discrete action is the
> application that motivates them.

## ii. Key results

> - `secondDifference` : the symmetric second difference of a profile.
> - `secondDifference_tendsto_of_tendsto_site` : the limit along any family of centres tending
>   to `x` and steps tending to zero.
> - `secondDifference_tendsto` : the `C^2` Taylor limit at a fixed centre.

## iv. References

> * J. D. Bekenstein, *Relativistic Gravitation Theory for the Modified Newtonian Dynamics
>   Paradigm* (2004), §II.1, Eqs. (2)–(3), for the continuum AQUAL Lagrangian and field equation.
>   (https://arxiv.org/html/astro-ph/0403694#S2.SS1) [ref: Bekenstein2004]

## A. The symmetric second difference

**`GeneralRelativity.secondDifference`**, a def, [line 62](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean#L62).

> The symmetric second difference of a profile.

```lean
noncomputable def secondDifference (φ : ℝ → ℝ) (x h : ℝ) : ℝ
```

## B. The Taylor limits

**`GeneralRelativity.secondDifference_tendsto_of_tendsto_site`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean#L116).

> The symmetric second difference of a `C^2` profile tends to the second derivative at the
> centre, along any family of centres `xk` tending to `x` and any steps `h` tending to zero. The
> proof uses Taylor's theorem with the Lagrange remainder at each moving centre, so no relation
> between the rate of the centre and the spacing is needed.

```lean
lemma secondDifference_tendsto_of_tendsto_site (φ : ℝ → ℝ) (hφ : ContDiff ℝ 2 φ)
    {ι : Type*} {l : Filter ι} {x : ℝ} (xk h : ι → ℝ)
    (hh : Filter.Tendsto h l (nhdsWithin (0 : ℝ) ({0}ᶜ)))
    (hx : Filter.Tendsto xk l (nhds x)) :
    Filter.Tendsto (fun k => secondDifference φ (xk k) (h k)) l (nhds (deriv (deriv φ) x))
```

**`GeneralRelativity.secondDifference_tendsto`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean#L184).

> The symmetric second difference of a `C^2` profile tends to the second
> derivative at the centre.  This is Taylor's theorem at order two.

```lean
lemma secondDifference_tendsto (φ : ℝ → ℝ) (hφ : ContDiff ℝ 2 φ) (x : ℝ) :
    Filter.Tendsto (fun h : ℝ => secondDifference φ x h)
      (nhdsWithin (0 : ℝ) ({0}ᶜ)) (nhds (deriv (deriv φ) x))
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/Analysis/SecondDifference.lean)
