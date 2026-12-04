---
declaration: module
origin: cited
lean: Cosmology.FLRW.LinearGrowth.GrowthEquation, Cosmology.FLRW.LinearGrowth.growthEquation_einsteinDeSitter_powerLaw_iff, Cosmology.FLRW.LinearGrowth.growthEquation_einsteinDeSitter_growingMode, Cosmology.FLRW.LinearGrowth.growthEquation_einsteinDeSitter_decayingMode, Cosmology.FLRW.LinearGrowth.MeszarosEquation, Cosmology.FLRW.LinearGrowth.meszarosEquation_growingMode, Cosmology.FLRW.LinearGrowth.deriv_comp_scaleFactor_div, Cosmology.FLRW.LinearGrowth.deriv_deriv_comp_scaleFactor_div
statement: formalized
proof: formalized
---

# Linear growth of matter perturbations

The module `PhyslibAlpha.Cosmology.FLRW.LinearGrowth`, [PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean): 13 declarations, 13 with a docstring.

## i. Overview

> Let `ρ` be the mean density of pressureless matter in an FLRW universe and `δ = δρ / ρ` the
> density contrast, the fractional overdensity relative to that mean. On scales much smaller than
> the Hubble radius `c / H`, where Newtonian gravity applies, a small `δ` obeys the linear growth
> equation `δ̈ + 2 H δ̇ = 4 π G ρ δ`. The term `2 H δ̇` is the Hubble drag: the expansion slows the
> collapse of an overdensity.
>
> In the Einstein-de Sitter universe, `a ∝ t^(2/3)`, `H = 2 / (3 t)` and `4 π G ρ = 2 / (3 t²)`.
> A power law `δ ∝ t^n` then solves the growth equation exactly when `n = 2/3` or `n = -1`. The
> first is the growing mode `δ ∝ a`, the second the decaying mode `δ ∝ t⁻¹`. So in a
> matter-dominated universe perturbations grow only as a power of the scale factor, not
> exponentially, and at late times only the growing mode survives.

## ii. Key results

> - `GrowthEquation`: the linear growth equation `δ̈ + 2 H δ̇ = 4 π G ρ δ`.
> - `growthEquation_einsteinDeSitter_powerLaw_iff`: in the Einstein-de Sitter universe,
>   `δ ∝ t^n` solves the growth equation if and only if `n = 2/3` or `n = -1`.
> - `growthEquation_einsteinDeSitter_growingMode`: the growing mode `δ ∝ a`.
> - `growthEquation_einsteinDeSitter_decayingMode`: the decaying mode `δ ∝ t⁻¹`.
> - `deriv_hubbleConstant_of_friedmannSolution`: `Ḣ = -4 π G (ρ + p / c²) + k c² / a²`.
> - `growthEquation_hubbleConstant`: with dust and a cosmological constant, the Hubble parameter
>   `H` solves the growth equation; in the matter era it is the decaying mode.
> - `growthEquation_reductionOfOrder`: reduction of order, a second solution `δ u` with
>   `u̇ = 1 / (a² δ²)`.
> - `growthEquation_hubbleConstant_mul`: with dust and a cosmological constant, `H u` with
>   `u̇ = 1 / (a H)²` solves the growth equation. This is the form of Heath's growing mode; that it
>   grows is not proved here.
> - `MeszarosEquation`, `meszarosEquation_growingMode`: in a universe of matter and radiation, the
>   matter density contrast as a function of `y = a / a_eq` has the growing mode `δ ∝ 1 + 3y/2`.
> - `growthEquation_iff_meszarosEquation`: the Mészáros equation is the linear growth equation
>   written in the variable `y`.

## iv. References

> * D. Tong, Lectures on Cosmology, Section 3.1.4, pages 141-142,
>   https://davidtong.org/pdfs/teaching/cosmology/cosmo3.pdf#page=14 [ref: tong\_cosmology]
> * P. Mészáros, The behaviour of point masses in an expanding cosmological substratum,
>   Astronomy and Astrophysics 37 (1974) 225. [ref: meszaros\_1974]
> * D. J. Heath, The growth of density perturbations in zero pressure Friedmann-Lemaître
>   universes, Monthly Notices of the Royal Astronomical Society 179 (1977) 351,
>   https://doi.org/10.1093/mnras/179.3.351, free at
>   https://ui.adsabs.harvard.edu/abs/1977MNRAS.179..351H [ref: heath\_1977]

## A. The linear growth equation

**`Cosmology.FLRW.LinearGrowth.GrowthEquation`**, a def, [line 84](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L84).

> The linear growth equation `δ̈ + 2 H δ̇ = 4 π G ρ δ` at time `t` for the density contrast `δ`
> of pressureless matter with mean density `ρ`, in an FLRW universe with scale factor `a`. Like
> `FirstOrderFriedmann`, it takes the scale factor and density as plain functions of time.

```lean
def GrowthEquation (a δ ρ : Time → ℝ) (G : ℝ) (t : Time) : Prop
```

## B. Growth in the Einstein-de Sitter universe

**`Cosmology.FLRW.LinearGrowth.growthEquation_einsteinDeSitter_powerLaw_iff`**, a lemma, [line 98](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L98).

> In a matter-dominated (Einstein-de Sitter) universe, a density contrast growing as a power of
> cosmic time, `δ = (t / t₀)^n`, solves the growth equation at `t > 0` only for the exponents of
> the growing mode `n = 2/3` and the decaying mode `n = -1`. Here `ρ = 1 / (6 π G t²)` is the
> Einstein-de Sitter dust density, as in
> `einsteinDeSitterScaleFactor_firstOrderFriedmann`.

```lean
lemma growthEquation_einsteinDeSitter_powerLaw_iff {t₀ : Time} {G n : ℝ} (ht₀ : 0 < t₀.val)
    (hG : 0 < G) {t : Time} (ht : 0 < t.val) :
    GrowthEquation (einsteinDeSitterScaleFactor t₀) (fun s => (s.val / t₀.val) ^ n)
      (fun s => 1 / (6 * π * G * s.val ^ 2)) G t ↔ n = 2 / 3 ∨ n = -1
```

**`Cosmology.FLRW.LinearGrowth.growthEquation_einsteinDeSitter_growingMode`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L118).

> The growing mode: in the Einstein-de Sitter universe the density contrast `δ ∝ a` solves the
> growth equation, so perturbations grow in step with the scale factor.

```lean
lemma growthEquation_einsteinDeSitter_growingMode {t₀ : Time} {G : ℝ} (ht₀ : 0 < t₀.val)
    (hG : 0 < G) {t : Time} (ht : 0 < t.val) :
    GrowthEquation (einsteinDeSitterScaleFactor t₀) (einsteinDeSitterScaleFactor t₀)
      (fun s => 1 / (6 * π * G * s.val ^ 2)) G t
```

**`Cosmology.FLRW.LinearGrowth.growthEquation_einsteinDeSitter_decayingMode`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L126).

> The decaying mode: in the Einstein-de Sitter universe the density contrast `δ ∝ t⁻¹` solves
> the growth equation.

```lean
lemma growthEquation_einsteinDeSitter_decayingMode {t₀ : Time} {G : ℝ} (ht₀ : 0 < t₀.val)
    (hG : 0 < G) {t : Time} (ht : 0 < t.val) :
    GrowthEquation (einsteinDeSitterScaleFactor t₀) (fun s => (s.val / t₀.val) ^ (-1 : ℝ))
      (fun s => 1 / (6 * π * G * s.val ^ 2)) G t
```

## C. Growth through matter-radiation equality: the Mészáros equation

> In a flat universe of matter and radiation, take as variable the scale factor in units of its
> value at matter-radiation equality, `y = a / a_eq`. Well inside the horizon the radiation is
> smooth, and the matter density contrast obeys the Mészáros equation
> `δ'' + (2 + 3y) / (2y (1 + y)) δ' - 3 / (2y (1 + y)) δ = 0`, where `'` is `d / dy`.
> Its growing mode is `δ ∝ 1 + 3y/2`: deep in the radiation era (`y ≪ 1`) the density contrast
> barely grows, and between `y = 0` and equality it grows only by a factor `5/2`. This is the
> Mészáros effect. Well after equality (`y ≫ 1`), `δ ∝ y ∝ a` as in the Einstein-de Sitter
> universe.
>
> The Mészáros equation follows from `GrowthEquation` by changing variable from `t` to `y`, using
> `ẏ = H y`, `ÿ = (ä / a) y` and the two Friedmann equations for matter and radiation.

**`Cosmology.FLRW.LinearGrowth.MeszarosEquation`**, a def, [line 152](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L152).

> The Mészáros equation `δ'' + (2 + 3y) / (2y (1 + y)) δ' - 3 / (2y (1 + y)) δ = 0` at
> `y = a / a_eq` for the matter density contrast `δ` as a function of `y`.

```lean
def MeszarosEquation (δ : ℝ → ℝ) (y : ℝ) : Prop
```

**`Cosmology.FLRW.LinearGrowth.meszarosEquation_growingMode`**, a lemma, [line 157](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L157).

> The growing mode `δ = 1 + 3y/2` solves the Mészáros equation for `y > 0`.

```lean
lemma meszarosEquation_growingMode {y : ℝ} (hy : 0 < y) :
    MeszarosEquation (fun y => 1 + 3 * y / 2) y
```

**`Cosmology.FLRW.LinearGrowth.deriv_comp_scaleFactor_div`**, a lemma, [line 170](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L170).

> The chain rule for a function `D` of `y = a / a_eq`: the time derivative of `D(a(t) / a_eq)`
> is `D'(y) ȧ / a_eq`.

```lean
lemma deriv_comp_scaleFactor_div {U : FLRW} {D : ℝ → ℝ} {aeq : ℝ} (haeq : 0 < aeq)
    (hD : DifferentiableOn ℝ D (Set.Ioi 0)) {t : Time} (ht : t ∈ U.I) :
    ∂ₜ (fun s => D (U.a s / aeq)) t = deriv D (U.a t / aeq) * (∂ₜ U.a t / aeq)
```

**`Cosmology.FLRW.LinearGrowth.deriv_deriv_comp_scaleFactor_div`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L179).

> The chain rule for a function `D` of `y = a / a_eq`: the second time derivative of
> `D(a(t) / a_eq)` is `D''(y) (ȧ / a_eq)² + D'(y) ä / a_eq`.

```lean
lemma deriv_deriv_comp_scaleFactor_div {U : FLRW} {D : ℝ → ℝ} {aeq : ℝ} (haeq : 0 < aeq)
    (hD : DifferentiableOn ℝ D (Set.Ioi 0)) (hD' : DifferentiableOn ℝ (deriv D) (Set.Ioi 0))
    {t : Time} (ht : t ∈ U.I) :
    ∂ₜ (∂ₜ (fun s => D (U.a s / aeq))) t = deriv (deriv D) (U.a t / aeq) *
      (∂ₜ U.a t / aeq) ^ 2 + deriv D (U.a t / aeq) * (∂ₜ (∂ₜ U.a) t / aeq)
```

**`Cosmology.FLRW.LinearGrowth.growthEquation_iff_meszarosEquation`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L202).

> In a flat FLRW universe of matter and radiation, with no cosmological constant, the growth
> equation for the density contrast `δ(t) = D(a(t) / a_eq)` is equivalent to the Mészáros
> equation for `D` at `y = a / a_eq`. Here `a_eq` is the scale factor at matter-radiation
> equality, where matter and radiation both have density `ρ_eq`, so that the matter density is
> `ρ_eq y⁻³` and the radiation density is `ρ_eq y⁻⁴`, with pressure `ρ_eq y⁻⁴ c² / 3`.

```lean
lemma growthEquation_iff_meszarosEquation {U : FLRW} {F : CosmicFluid} {G aeq ρe : ℝ}
    {c : SpeedOfLight} {ρ : Time → ℝ} {D : ℝ → ℝ} (h : U.FriedmannSolution F 0 G c)
    (hk : U.geometry.curvature = 0) (haeq : 0 < aeq) (hGρ : 0 < G * ρe)
    (hD : DifferentiableOn ℝ D (Set.Ioi 0)) (hD' : DifferentiableOn ℝ (deriv D) (Set.Ioi 0))
    {t : Time} (ht : t ∈ U.I)
    (hF : F.ρ t = ρe * ((aeq / U.a t) ^ 3 + (aeq / U.a t) ^ 4))
    (hp : F.p t = ρe * (aeq / U.a t) ^ 4 * (c : ℝ) ^ 2 / 3)
    (hρ : ρ t = ρe * (aeq / U.a t) ^ 3) :
    GrowthEquation U.a (fun s => D (U.a s / aeq)) ρ G t ↔ MeszarosEquation D (U.a t / aeq)
```

## D. The decaying mode with dust and a cosmological constant

> For any solution of the Friedmann equations, `Ḣ = -4 π G (ρ + p / c²) + k c² / a²`. For an
> FLRW universe filled with dust and a cosmological constant, of any spatial curvature,
> differentiating once more and using the continuity equation `ρ̇ = -3 H ρ` of dust shows that the
> Hubble parameter `H` itself solves the linear growth equation. In an expanding universe with
> `k ≤ 0`, `H` decreases, and during matter domination it is the decaying mode `H ∝ t⁻¹` of the
> Einstein-de Sitter universe. A second solution follows by reduction of order (section E).

**`Cosmology.FLRW.LinearGrowth.deriv_hubbleConstant_of_friedmannSolution`**, a lemma, [line 260](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L260).

> For an FLRW model that solves the Friedmann equations,
> `Ḣ = -4 π G (ρ + p / c²) + k c² / a²` on the interval of the model, with `k` the curvature
> parameter.

```lean
lemma deriv_hubbleConstant_of_friedmannSolution {U : FLRW} {F : CosmicFluid} {Λ G : ℝ}
    {c : SpeedOfLight} (h : U.FriedmannSolution F Λ G c) {t : Time} (ht : t ∈ U.I) :
    ∂ₜ (hubbleConstant U.a) t = -(4 * π * G * (F.ρ t + F.p t / (c : ℝ) ^ 2)) +
      U.geometry.curvature * (c : ℝ) ^ 2 / U.a t ^ 2
```

**`Cosmology.FLRW.LinearGrowth.growthEquation_hubbleConstant`**, a lemma, [line 280](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L280).

> In an FLRW model filled with dust that solves the Friedmann equations with a cosmological
> constant, the Hubble parameter `H` solves the linear growth equation for the density contrast.
> In an expanding universe with `k ≤ 0` it decreases, and in the matter era it is the decaying
> mode `∝ t⁻¹`.

```lean
lemma growthEquation_hubbleConstant {U : FLRW} {F : CosmicFluid} {Λ G : ℝ} {c : SpeedOfLight}
    (h : U.FriedmannSolution F Λ G c) (hp : F.p = fun _ => 0) (hG : G ≠ 0)
    (hdρ : DifferentiableOn ℝ F.ρ U.I) {t : Time} (ht : t ∈ U.I) :
    GrowthEquation U.a (hubbleConstant U.a) F.ρ G t
```

## E. The growing mode by reduction of order

> Given one solution `δ₁` of the linear growth equation, a second one is `δ₁ u`, where
> `u̇ = 1 / (a² δ₁²)`. With dust and a cosmological constant, taking `δ₁ = H` from section D gives
> `D = H u` with `u̇ = 1 / (a H)²`. Since `u` is fixed only up to a constant, `D` is fixed only up to
> adding a multiple of `H`. Taking `u = ∫ dt / (a H)²` from the Big Bang gives Heath's closed form
> for the growing mode in these universes; here only the fact that `H u` is a solution is proved.

**`Cosmology.FLRW.LinearGrowth.growthEquation_reductionOfOrder`**, a lemma, [line 330](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L330).

> Reduction of order: one solution `δ` of the linear growth equation gives a second one `δ u`,
> where the function of time `u` has `u̇ = 1 / (a² δ²)`. This holds on an open set `S` of times
> on which the scale factor `a` and `δ` are nonzero.

```lean
lemma growthEquation_reductionOfOrder {a δ ρ u : Time → ℝ} {G : ℝ} {S : Set Time}
    (hS : IsOpen S) (ha_diff : DifferentiableOn ℝ a S) (hdδ : DifferentiableOn ℝ δ S)
    (hdδ' : DifferentiableOn ℝ (∂ₜ δ) S) (hu : ∀ s ∈ S, ∂ₜ u s = 1 / (a s ^ 2 * δ s ^ 2))
    (ha : ∀ s ∈ S, a s ≠ 0) (hδ : ∀ s ∈ S, δ s ≠ 0) {t : Time} (ht : t ∈ S)
    (h : GrowthEquation a δ ρ G t) : GrowthEquation a (fun s => δ s * u s) ρ G t
```

**`Cosmology.FLRW.LinearGrowth.growthEquation_hubbleConstant_mul`**, a lemma, [line 383](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean#L383).

> The second mode from the Hubble parameter: with dust and a cosmological constant, if the
> function of time `u` has `u̇ = 1 / (a H)²`, then `H u` solves the linear growth equation, on an
> open set `S` of times where `H ≠ 0`. With `u = ∫ dt / (a H)²` from the Big Bang this is Heath's
> growing mode `D = H ∫ dt / (a H)²`; other choices of `u` add a multiple of the solution `H`.

```lean
lemma growthEquation_hubbleConstant_mul {U : FLRW} {F : CosmicFluid} {Λ G : ℝ}
    {c : SpeedOfLight} (h : U.FriedmannSolution F Λ G c) (hp : F.p = fun _ => 0) (hG : G ≠ 0)
    (hdρ : DifferentiableOn ℝ F.ρ U.I) {u : Time → ℝ} {S : Set Time} (hS : IsOpen S)
    (hS_sub : S ⊆ U.I) (hH : ∀ s ∈ S, hubbleConstant U.a s ≠ 0)
    (hu : ∀ s ∈ S, ∂ₜ u s = 1 / (U.a s ^ 2 * hubbleConstant U.a s ^ 2)) {t : Time}
    (ht : t ∈ S) : GrowthEquation U.a (fun s => hubbleConstant U.a s * u s) F.ρ G t
```

## Depends on

- [Exact solutions of the Friedmann equations](../../../physlib/cosmology/flrw/solutions.md)

## Proof depends on

- [Matter content of FLRW cosmology](../../../physlib/cosmology/flrw/mattercontent.md)

## Sources

- [PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean)
