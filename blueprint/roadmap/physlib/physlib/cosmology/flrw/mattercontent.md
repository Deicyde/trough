---
declaration: module
origin: cited
lean: Cosmology.FLRW.FriedmannEquation.ContinuityEquation, Cosmology.FLRW.FriedmannEquation.deriv_firstOrderFriedmann, Cosmology.FLRW.FriedmannEquation.continuityEquation_of_friedmann, Cosmology.FLRW.FriedmannEquation.secondOrderFriedmann_of_continuityEquation, Cosmology.FLRW.FriedmannSolution.continuityEquation, Cosmology.CosmicFluid.EquationOfState, Cosmology.FLRW.FriedmannEquation.deriv_of_continuityEquation_eos, Cosmology.FLRW.FriedmannEquation.deriv_of_continuityEquation_barotropic
statement: formalized
proof: formalized
---

# Matter content of FLRW cosmology

The module `Physlib.Cosmology.FLRW.MatterContent`, [Physlib/Cosmology/FLRW/MatterContent.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean): 16 declarations, 16 with a docstring.

## i. Overview

> This file describes the matter content of a Friedmann-Lemaître-Robertson-Walker universe
> through the continuity equation `∂ₜ ρ + 3 H (ρ + p / c²) = 0` of the cosmic fluid and its
> relation to the two Friedmann equations of `Physlib.Cosmology.FLRW.Basic`: the continuity
> equation follows from the first-order equation (holding at all times near the instant
> considered) and the second-order equation, and conversely the second-order equation follows
> from the first-order equation and the continuity equation whenever `∂ₜ a ≠ 0`. The three
> equations are therefore not independent, but not symmetrically so: where `∂ₜ a = 0` the
> first-order and the continuity equations leave `p` unconstrained, while the second-order
> equation still fixes `ρ + 3 p / c²` (the Einstein static universe of
> `Physlib.Cosmology.FLRW.Solutions`). The two Friedmann equations are the primitive pair, and
> the continuity equation is derived from them; accordingly, the proposition
> `FLRW.FriedmannSolution` consists of the two Friedmann equations, and the continuity equation is
> the lemma `FLRW.FriedmannSolution.continuityEquation`. For a barotropic equation of state
> `p = w ρ c²` with constant `w`, the continuity equation gives the density scaling law
> `ρ ∝ a^(-3(1+w))`, specialised to dust, radiation and vacuum energy;
> `CosmicFluid.EquationOfState` lets the equation-of-state parameter `w` depend on time, as in
> models of dynamical dark energy, with constant `w` as its barotropic case; and the cosmological
> constant is equivalent to a `w = -1` fluid of density `ρ_Λ = Λ c² / (8 π G)`. …
>
> Time derivatives of curves `Time → ℝ` are computed through the bridge
> `Time.hasDerivAt_mk_of_differentiableAt` to Mathlib's `HasDerivAt` on `ℝ`.

## ii. Key results

> - `ContinuityEquation`: the continuity equation at an instant `t`.
> - `deriv_firstOrderFriedmann`: the time derivative of the first-order Friedmann equation,
>   `2 H (a''/a - H²) = (8 π G / 3) ρ' + 2 k c² H / a²`.
> - `continuityEquation_of_friedmann`: the continuity equation follows from the two Friedmann
>   equations.
> - `secondOrderFriedmann_of_continuityEquation`: the second-order Friedmann equation follows
>   from the first-order equation and the continuity equation when `∂ₜ a ≠ 0`.
> - `FLRW.FriedmannSolution.continuityEquation`: the continuity equation holds on the interval of
>   an FLRW model whose cosmic fluid solves the Friedmann equations.
> - `CosmicFluid.EquationOfState`: the condition `p = w ρ c²` on the pressure of a cosmic fluid,
>   with an equation-of-state parameter `w` that may depend on time;
>   `deriv_of_continuityEquation_eos`: under its continuity equation,
>   `∂ₜ ρ = -3 (1 + w) H ρ`.
> - `density_scaling`: under the barotropic
>   continuity equation at all times, `ρ t = ρ t₀ (a t / a t₀)^(-3(1+w))`;
>   `continuityEquation_of_scaling`: the converse; `density_scaling_dust`,
>   `density_scaling_radiation`, `density_scaling_vacuum`: `ρ ∝ a⁻³`, `ρ ∝ a⁻⁴`, `ρ` constant.
> - `firstOrderFriedmann_iff_lambdaFluid`, `secondOrderFriedmann_iff_lambdaFluid`: the Friedmann
>   equations with `Λ` are the Friedmann equations without `Λ` for the fluid `ρ + ρ_Λ`, `p + p_Λ`,
>   where `ρ_Λ = Λ c² / (8 π G)` and `p_Λ = - ρ_Λ c²` (`cosmologicalConstantDensity` and
>   `cosmologicalConstantPressure`, defined in `Physlib.Cosmology.FLRW.Basic`);
>   `equationOfState_cosmologicalConstant`: `p_Λ` and `ρ_Λ` obey the `w = -1` equation of state.

## iv. References

> * D. Tong, Cosmology, Cambridge Part II lecture notes (2019), Section 1.2.1 (perfect fluids: the
>   energy density and the pressure are two quantities, related by the equation of state
>   `P = P(ρ)`, with `P = w ρ` as in (1.35)),
>   https://davidtong.org/pdfs/teaching/cosmology/cosmo.pdf [ref: tong\_cosmology]

## A. The continuity equation

### A.1. The definition

**`Cosmology.FLRW.FriedmannEquation.ContinuityEquation`**, a def, [line 109](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L109).

> The continuity equation of the cosmic fluid at the instant `t`:
> `∂ₜ ρ + 3 H (ρ + p / c²) = 0`, with `H = hubbleConstant a`.

```lean
def ContinuityEquation (a ρ p : Time → ℝ) (c : SpeedOfLight) (t : Time) : Prop
```

### A.2. The derivative of the first-order Friedmann equation

**`Cosmology.FLRW.FriedmannEquation.deriv_firstOrderFriedmann`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L120).

> Differentiating the first-order Friedmann equation, assumed at all times near `t`, at `t`:
> `2 H (a''/a - H²) = (8 π G / 3) ρ' + 2 k c² H / a²`.

```lean
lemma deriv_firstOrderFriedmann {a ρ : Time → ℝ} {k Λ G : ℝ} {c : SpeedOfLight} {t : Time}
    (ha : a t ≠ 0) (hd1 : DifferentiableAt ℝ a t) (hd2 : DifferentiableAt ℝ (∂ₜ a) t)
    (hdρ : DifferentiableAt ℝ ρ t) (hF1 : ∀ᶠ s in 𝓝 t, FirstOrderFriedmann a ρ k Λ G c s) :
    2 * (∂ₜ a t / a t) * (∂ₜ (∂ₜ a) t / a t - (∂ₜ a t / a t) ^ 2)
      = 8 * π * G / 3 * ∂ₜ ρ t + 2 * k * (c : ℝ) ^ 2 * (∂ₜ a t / a t) / (a t) ^ 2
```

### A.3. Continuity from the Friedmann equations

**`Cosmology.FLRW.FriedmannEquation.continuityEquation_of_friedmann`**, a lemma, [line 150](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L150).

> The continuity equation follows from the first-order Friedmann equation, assumed at all
> times near `t`, and the second-order Friedmann equation at `t`; `a` must be twice
> differentiable and `ρ` differentiable at `t`.

```lean
lemma continuityEquation_of_friedmann {a ρ p : Time → ℝ} {k Λ G : ℝ} {c : SpeedOfLight}
    {t : Time} (hG : G ≠ 0) (ha : a t ≠ 0) (hd1 : DifferentiableAt ℝ a t)
    (hd2 : DifferentiableAt ℝ (∂ₜ a) t)
    (hdρ : DifferentiableAt ℝ ρ t) (hF1 : ∀ᶠ s in 𝓝 t, FirstOrderFriedmann a ρ k Λ G c s)
    (hF2 : SecondOrderFriedmann a ρ p Λ G c t) :
    ContinuityEquation a ρ p c t
```

### A.4. The second-order Friedmann equation from continuity

**`Cosmology.FLRW.FriedmannEquation.secondOrderFriedmann_of_continuityEquation`**, a lemma, [line 175](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L175).

> The second-order Friedmann equation at `t` follows from the first-order Friedmann
> equation, assumed at all times near `t`, and the continuity equation at `t`, provided
> `∂ₜ a t ≠ 0`. Together with `continuityEquation_of_friedmann`, the three equations are not
> independent.

```lean
lemma secondOrderFriedmann_of_continuityEquation {a ρ p : Time → ℝ} {k Λ G : ℝ}
    {c : SpeedOfLight} {t : Time} (ha : a t ≠ 0) (ha' : ∂ₜ a t ≠ 0) (hd1 : DifferentiableAt ℝ a t)
    (hd2 : DifferentiableAt ℝ (∂ₜ a) t) (hdρ : DifferentiableAt ℝ ρ t)
    (hF1 : ∀ᶠ s in 𝓝 t, FirstOrderFriedmann a ρ k Λ G c s)
    (hC : ContinuityEquation a ρ p c t) :
    SecondOrderFriedmann a ρ p Λ G c t
```

### A.5. The continuity equation of a solution of the Friedmann equations

**`Cosmology.FLRW.FriedmannSolution.continuityEquation`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L202).

> If the FLRW model `U` filled with the cosmic fluid `F` solves the Friedmann equations, the
> continuity equation holds at every time of the interval `U.I` at which the energy density is
> differentiable: it is obtained from the two Friedmann equations through
> `continuityEquation_of_friedmann`.

```lean
lemma _root_.Cosmology.FLRW.FriedmannSolution.continuityEquation {U : FLRW} {F : CosmicFluid}
    {Λ G : ℝ} {c : SpeedOfLight} (h : U.FriedmannSolution F Λ G c) (hG : G ≠ 0) {t : Time}
    (ht : t ∈ U.I) (hdρ : DifferentiableAt ℝ F.ρ t) :
    ContinuityEquation U.a F.ρ F.p c t
```

## B. The barotropic equation of state and the density scaling law

### B.1. The equation of state

**`Cosmology.CosmicFluid.EquationOfState`**, a def, [line 229](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L229).

> The pressure `F.p` and the density `F.ρ` of the cosmic fluid `F` obey the equation of state
> `p = w ρ c²` at all times, with equation-of-state parameter `w`, which may depend on time. The
> pressure of a cosmic fluid is any function of time and this is a condition on it, so `w` is the
> ratio `p / (ρ c²)` wherever `ρ ≠ 0`. A
> constant `w`, written `fun _ => w`, is a barotropic equation of state: dust (`w = 0`), radiation
> (`w = 1/3`) and vacuum energy (`w = -1`). Dark-energy models such as the
> Chevallier-Polarski-Linder parametrization let `w` evolve with the scale factor.

```lean
def _root_.Cosmology.CosmicFluid.EquationOfState (F : CosmicFluid) (w : Time → ℝ)
    (c : SpeedOfLight) : Prop
```

**`Cosmology.FLRW.FriedmannEquation.deriv_of_continuityEquation_eos`**, a lemma, [line 235](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L235).

> Under the continuity equation with `p = w ρ c²`, `∂ₜ ρ = -3 (1 + w) H ρ`, with `w`
> evaluated at the same time.

```lean
lemma deriv_of_continuityEquation_eos {a w : Time → ℝ} {F : CosmicFluid} {c : SpeedOfLight}
    {t : Time} (hp : F.EquationOfState w c) (hC : ContinuityEquation a F.ρ F.p c t) :
    ∂ₜ F.ρ t = -3 * (1 + w t) * hubbleConstant a t * F.ρ t
```

**`Cosmology.FLRW.FriedmannEquation.deriv_of_continuityEquation_barotropic`**, a lemma, [line 247](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L247).

> Under the barotropic continuity equation, `∂ₜ ρ = -3 (1 + w) H ρ`.

```lean
lemma deriv_of_continuityEquation_barotropic {a : Time → ℝ} {F : CosmicFluid} {w : ℝ}
    {c : SpeedOfLight} {t : Time} (hp : F.EquationOfState (fun _ => w) c)
    (hC : ContinuityEquation a F.ρ F.p c t) :
    ∂ₜ F.ρ t = -3 * (1 + w) * hubbleConstant a t * F.ρ t
```

### B.2. The density scaling law

**`Cosmology.FLRW.FriedmannEquation.density_scaling`**, a lemma, [line 262](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L262).

> The density scaling law: under the barotropic continuity equation at all times, with `a`
> and `ρ` differentiable and `a > 0`, `ρ t = ρ t₀ (a t / a t₀)^(-3(1+w))`. The proof shows that
> `ρ a^(3(1+w))` has zero derivative along the time chart.

```lean
lemma density_scaling {a : Time → ℝ} {F : CosmicFluid} {w : ℝ} {c : SpeedOfLight}
    (hd1 : Differentiable ℝ a) (hdρ : Differentiable ℝ F.ρ) (hapos : ∀ s, 0 < a s)
    (hp : F.EquationOfState (fun _ => w) c) (hC : ∀ s, ContinuityEquation a F.ρ F.p c s)
    (t t₀ : Time) :
    F.ρ t = F.ρ t₀ * (a t / a t₀) ^ (-(3 * (1 + w)))
```

**`Cosmology.FLRW.FriedmannEquation.continuityEquation_of_scaling`**, a lemma, [line 292](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L292).

> Conversely, `ρ = ρ₀ (a / a₀)^(-3(1+w))` satisfies the barotropic continuity equation at
> all times, for `a` differentiable and positive.

```lean
lemma continuityEquation_of_scaling {a : Time → ℝ} {F : CosmicFluid} {w : ℝ}
    {c : SpeedOfLight} {ρ₀ a₀ : ℝ} (ha₀ : a₀ ≠ 0) (hd1 : Differentiable ℝ a)
    (hapos : ∀ s, 0 < a s) (hρ : F.ρ = fun s => ρ₀ * (a s / a₀) ^ (-(3 * (1 + w))))
    (hp : F.EquationOfState (fun _ => w) c) (t : Time) :
    ContinuityEquation a F.ρ F.p c t
```

### B.3. Dust, radiation and vacuum energy

**`Cosmology.FLRW.FriedmannEquation.density_scaling_dust`**, a lemma, [line 320](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L320).

> Dust, `w = 0`: `ρ ∝ a⁻³`.

```lean
lemma density_scaling_dust {a : Time → ℝ} {F : CosmicFluid} {c : SpeedOfLight}
    (hd1 : Differentiable ℝ a) (hdρ : Differentiable ℝ F.ρ) (hapos : ∀ s, 0 < a s)
    (hp : F.EquationOfState (fun _ => 0) c) (hC : ∀ s, ContinuityEquation a F.ρ F.p c s)
    (t t₀ : Time) :
    F.ρ t = F.ρ t₀ * (a t₀ / a t) ^ 3
```

**`Cosmology.FLRW.FriedmannEquation.density_scaling_radiation`**, a lemma, [line 331](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L331).

> Radiation, `w = 1/3`: `ρ ∝ a⁻⁴`.

```lean
lemma density_scaling_radiation {a : Time → ℝ} {F : CosmicFluid} {c : SpeedOfLight}
    (hd1 : Differentiable ℝ a) (hdρ : Differentiable ℝ F.ρ) (hapos : ∀ s, 0 < a s)
    (hp : F.EquationOfState (fun _ => 1 / 3) c) (hC : ∀ s, ContinuityEquation a F.ρ F.p c s)
    (t t₀ : Time) :
    F.ρ t = F.ρ t₀ * (a t₀ / a t) ^ 4
```

**`Cosmology.FLRW.FriedmannEquation.density_scaling_vacuum`**, a lemma, [line 342](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L342).

> Vacuum energy, `w = -1`: `ρ` is constant.

```lean
lemma density_scaling_vacuum {a : Time → ℝ} {F : CosmicFluid} {c : SpeedOfLight}
    (hd1 : Differentiable ℝ a) (hdρ : Differentiable ℝ F.ρ) (hapos : ∀ s, 0 < a s)
    (hp : F.EquationOfState (fun _ => -1) c) (hC : ∀ s, ContinuityEquation a F.ρ F.p c s)
    (t t₀ : Time) :
    F.ρ t = F.ρ t₀
```

## C. The cosmological constant as a fluid

> The density `cosmologicalConstantDensity` and the pressure `cosmologicalConstantPressure` of the
> cosmological constant, and the cosmic fluid `CosmicFluid.addCosmologicalConstant` with the
> cosmological constant folded in, are defined in `Physlib.Cosmology.FLRW.Basic`.

**`Cosmology.FLRW.FriedmannEquation.firstOrderFriedmann_iff_lambdaFluid`**, a lemma, [line 362](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L362).

> The first-order Friedmann equation with `Λ` is the first-order Friedmann equation without
> `Λ` for the density `ρ + ρ_Λ`.

```lean
lemma firstOrderFriedmann_iff_lambdaFluid {a ρ : Time → ℝ} {k Λ G : ℝ} {c : SpeedOfLight}
    {t : Time} (hG : G ≠ 0) :
    FirstOrderFriedmann a ρ k Λ G c t ↔
      FirstOrderFriedmann a (fun s => ρ s + cosmologicalConstantDensity Λ G c) k 0 G c t
```

**`Cosmology.FLRW.FriedmannEquation.secondOrderFriedmann_iff_lambdaFluid`**, a lemma, [line 377](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L377).

> The second-order Friedmann equation with `Λ` is the second-order Friedmann equation
> without `Λ` for the density `ρ + ρ_Λ` and the pressure `p + p_Λ`.

```lean
lemma secondOrderFriedmann_iff_lambdaFluid {a ρ p : Time → ℝ} {Λ G : ℝ} {c : SpeedOfLight}
    {t : Time} (hG : G ≠ 0) :
    SecondOrderFriedmann a ρ p Λ G c t ↔
      SecondOrderFriedmann a (fun s => ρ s + cosmologicalConstantDensity Λ G c)
        (fun s => p s + cosmologicalConstantPressure Λ G c) 0 G c t
```

**`Cosmology.FLRW.FriedmannEquation.equationOfState_cosmologicalConstant`**, a lemma, [line 395](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean#L395).

> The cosmological constant obeys the barotropic equation of state with `w = -1`:
> `p_Λ = -ρ_Λ c²`.

```lean
lemma equationOfState_cosmologicalConstant (Λ G : ℝ) (c : SpeedOfLight) :
    (CosmicFluid.empty.addCosmologicalConstant Λ G c).EquationOfState (fun _ => -1) c
```

…

## Depends on

- [The Friedmann-Lemaître-Robertson-Walker metric](basic.md)

## Sources

- [Physlib/Cosmology/FLRW/MatterContent.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Cosmology/FLRW/MatterContent.lean)
