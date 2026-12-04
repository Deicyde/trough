---
declaration: module
origin: cited
lean: PhyslibAlpha.Hydrogen.laplacian_regBoundState, PhyslibAlpha.Hydrogen.boundState_eq_regG, PhyslibAlpha.Hydrogen.contDiff_regBoundState, PhyslibAlpha.Hydrogen.integral_regBoundState_mul_sum_deriv_deriv, PhyslibAlpha.Hydrogen.momentumOperator_apply_schwartzEquiv, PhyslibAlpha.Hydrogen.momentumSqOperator_apply_schwartzEquiv, PhyslibAlpha.Hydrogen.momentumCLM_momentumCLM_apply, PhyslibAlpha.Hydrogen.kineticOperator_apply_of_eq_schwartzEquiv
statement: formalized
proof: formalized
---

# The hydrogen bound states are eigenvectors of the adjoint Hamiltonian

The module `PhyslibAlpha.QuantumMechanics.Hydrogen.BoundStatesAdjoint`, [PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean): 33 declarations, 30 with a docstring.

> The weak eigenvalue equation of the hydrogen bound states and their eigenvalues for the adjoint
> Hamiltonian `H†`.

## i. Overview

> The bound states are not smooth at the nucleus, so they do not lie in the domain of
> `H.hamiltonianOperator` (whose kinetic part is defined on Schwartz maps). They satisfy the
> eigenvalue equation weakly, `⟪E ψ, φ⟫ = ⟪ψ, H φ⟫` for all `φ` in the domain of `H`: this follows
> from Green's identity for the regularised bound states `ψ_ε` (`GreenIdentity.lean`) and the limit
> `ε → 0` by dominated convergence. Since `H` is densely defined
> (`HydrogenAtom.hamiltonianOperator_hasDenseDomain`), the weak eigenvalue equation says that the
> bound states are eigenvectors of the adjoint `H†`. When `H` is essentially self-adjoint, `H†` is
> the closure of `H`.

## ii. Key results

> - `integral_boundState_mul_hamiltonian` : Green's identity `∫ ψ H f = ∫ (H ψ) f` for a bound state
>   `ψ` and a Schwartz map `f`.
> - `inner_boundStateHS_hamiltonianOperator` : the weak eigenvalue equation
>   `⟪E ψ, φ⟫ = ⟪ψ, H φ⟫` for `φ` in the domain of the Hamiltonian.
> - `boundStateHS_mem_adjoint_domain`, `adjoint_boundStateHS` : the bound states are eigenvectors of
>   the adjoint `H†` with the Bohr energies.
> - `adjoint_boundStateMapHS` : the same for all sums of bound states of one level.
> - `exists_finrank_eigenvectors_adjoint_three`, `exists_finrank_eigenvectors_adjoint_three_complex` :
>   in three dimensions `E_n` is an eigenvalue of `H†` of (real, and complex) multiplicity at least
>   `(n + 1)²`.

## iv. References

> - None.

## A. Regularised bound states

**`PhyslibAlpha.Hydrogen.laplacian_regBoundState`**, a lemma, [line 72](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L72).

> Away from the origin, `Δψ_ε = ((4l + 2d) G_ε' + 4‖y‖² G_ε'') P` for a homogeneous harmonic `P`
> of degree `l` (also for `ε = 0`, where `ψ_0` is the bound state).

```lean
lemma laplacian_regBoundState {d : ℕ} (κ : ℝ) (N α : ℕ) {l : ℕ}
    {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l) (ε : ℝ) {y : Space d}
    (hy : y ≠ 0) :
    Δ (fun y => regG (radialFactor κ N α) ε (‖y‖ ^ 2) * toFun P y) y =
      ((4 * l + 2 * d) * regG' (radialFactor' κ N α) ε (‖y‖ ^ 2) +
        4 * ‖y‖ ^ 2 * regG'' (radialFactor' κ N α) (radialFactor'' κ N α) ε (‖y‖ ^ 2)) *
          toFun P y
```

**`PhyslibAlpha.Hydrogen.boundState_eq_regG`**, a lemma, [line 94](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L94).

> The bound state is the regularised bound state at `ε = 0`.

```lean
lemma boundState_eq_regG (H : QuantumMechanics.HydrogenAtom d) (N l : ℕ)
    (P : MvPolynomial (Fin d) ℝ) :
    boundState H N l (toFun P) = fun y =>
      regG (radialFactor (boundKappa H (N + l)) N (2 * l + d - 2)) 0 (‖y‖ ^ 2) *
        toFun P y
```

**`PhyslibAlpha.Hydrogen.contDiff_regBoundState`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L104).

> The regularised bound state `ψ_ε(y) = R(√(‖y‖² + ε²)) P(y)` is twice continuously
> differentiable for `ε ≠ 0`.

```lean
lemma contDiff_regBoundState {d : ℕ} (κ : ℝ) (N α : ℕ) (P : MvPolynomial (Fin d) ℝ) {ε : ℝ}
    (hε : ε ≠ 0) :
    ContDiff ℝ 2 (fun y : Space d => regG (radialFactor κ N α) ε (‖y‖ ^ 2) * toFun P y)
```

**`PhyslibAlpha.Hydrogen.integral_regBoundState_mul_sum_deriv_deriv`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L119).

> **Green's identity for the regularised bound state** `ψ_ε(y) = R(√(‖y‖² + ε²)) P(y)`,
> `R = radialFactor κ N α` with `κ ≥ 0`.

```lean
lemma integral_regBoundState_mul_sum_deriv_deriv {d : ℕ} {κ : ℝ} (hκ : 0 ≤ κ) (N α : ℕ)
    (P : MvPolynomial (Fin d) ℝ) {ε : ℝ} (hε : ε ≠ 0) (f : 𝓢(Space d, ℂ)) :
    ∫ y, ((regG (radialFactor κ N α) ε (‖y‖ ^ 2) * toFun P y : ℝ) : ℂ) *
        ∑ i, ∂[i] (∂[i] ⇑f) y =
      ∫ y, ((∑ i, ∂[i] (∂[i] (fun y => regG (radialFactor κ N α) ε (‖y‖ ^ 2) * toFun P y)) y :
        ℝ) : ℂ) * f y
```

## B. The weak eigenvalue equation

**`PhyslibAlpha.Hydrogen.momentumOperator_apply_schwartzEquiv`**, a lemma, [line 178](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L178).

> On (the class of) a Schwartz map `g`, the momentum operator acts as `𝐩ᵢ g`.

```lean
lemma momentumOperator_apply_schwartzEquiv {d : ℕ} (i : Fin d) (g : 𝓢(Space d, ℂ)) :
    𝓟 i (schwartzEquiv volume g) = schwartzEquiv volume (𝐩 i g)
```

**`PhyslibAlpha.Hydrogen.momentumSqOperator_apply_schwartzEquiv`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L183).

> On (the class of) a Schwartz map `f`, the momentum squared acts as `Σᵢ 𝐩ᵢ 𝐩ᵢ f`.

```lean
lemma momentumSqOperator_apply_schwartzEquiv {d : ℕ} (f : 𝓢(Space d, ℂ))
    (h : ((schwartzEquiv volume f : SchwartzSubmodule d) : SpaceDHilbertSpace d) ∈
      (momentumSqOperator (d := d)).domain) :
    momentumSqOperator ⟨_, h⟩ =
      ((schwartzEquiv volume (∑ i, 𝐩 i (𝐩 i f)) : SchwartzSubmodule d) : SpaceDHilbertSpace d)
```

**`PhyslibAlpha.Hydrogen.momentumCLM_momentumCLM_apply`**, a lemma, [line 200](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L200).

> Applying the momentum operator twice in the direction `i` to a Schwartz map gives
> `-ℏ² ∂ᵢ∂ᵢ f`.

```lean
lemma momentumCLM_momentumCLM_apply {d : ℕ} (i : Fin d) (f : 𝓢(Space d, ℂ)) (y : Space d) :
    (𝐩 i (𝐩 i f)) y = -((Constants.ℏ : ℝ) : ℂ) ^ 2 * ∂[i] (∂[i] ⇑f) y
```

**`PhyslibAlpha.Hydrogen.kineticOperator_apply_of_eq_schwartzEquiv`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L213).

> On (the class of) a Schwartz map `f`, the kinetic operator acts as `(2m)⁻¹ Σᵢ 𝐩ᵢ 𝐩ᵢ f`.

```lean
lemma kineticOperator_apply_of_eq_schwartzEquiv (H : HydrogenAtom d)
    (x : H.kineticOperator.domain) (f : 𝓢(Space d, ℂ))
    (hx : (x : SpaceDHilbertSpace d) = (schwartzEquiv volume f : SchwartzSubmodule d)) :
    H.kineticOperator x = ((2 * H.m : ℝ)⁻¹ : ℂ) •
      ((schwartzEquiv volume (∑ i, 𝐩 i (𝐩 i f)) : SchwartzSubmodule d) :
        SpaceDHilbertSpace d)
```

**`PhyslibAlpha.Hydrogen.potentialOperator_apply_ae`**, a lemma, [line 237](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L237).

> The potential operator of the hydrogen atom acts by multiplication with `V`, almost
> everywhere.

```lean
lemma potentialOperator_apply_ae (H : HydrogenAtom d) (x : H.potentialOperator.domain) :
    (H.potentialOperator x : SpaceDHilbertSpace d) =ᵐ[volume]
      fun y => (H.potential y : ℂ) * (x : SpaceDHilbertSpace d) y
```

**`PhyslibAlpha.Hydrogen.hamiltonianOperator_apply_ae`**, a lemma, [line 252](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L252).

> A vector `φ` in the domain of the Hamiltonian is (the class of) a Schwartz map `f`, and
> `H φ = -ℏ²/(2m) Σᵢ ∂ᵢ∂ᵢ f + V f` almost everywhere.

```lean
lemma hamiltonianOperator_apply_ae (H : HydrogenAtom d) (φ : H.hamiltonianOperator.domain) :
    ∃ f : 𝓢(Space d, ℂ), (φ : SpaceDHilbertSpace d) =ᵐ[volume] f ∧
      H.hamiltonianOperator φ =ᵐ[volume] fun y =>
        (-((Constants.ℏ : ℝ) : ℂ) ^ 2 / (2 * H.m)) * ∑ i, ∂[i] (∂[i] ⇑f) y +
          (H.potential y : ℂ) * f y
```

**`PhyslibAlpha.Hydrogen.abs_radialLaplacianCoeff_le`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L289).

> An elementary bound for the coefficient of the radial Laplacian: for `0 < r ≤ ρ` and `c ≥ 0`,
> `|c a₁/(2ρ) + 4r² (a₂ - a₁/ρ)/(4ρ²)| ≤ (c + 1) B₁/r + B₂` whenever `|a₁| ≤ B₁` and `|a₂| ≤ B₂`.

```lean
lemma abs_radialLaplacianCoeff_le {r ρ c a₁ a₂ B₁ B₂ : ℝ} (hr : 0 < r) (hrρ : r ≤ ρ)
    (hc : 0 ≤ c) (h₁ : |a₁| ≤ B₁) (h₂ : |a₂| ≤ B₂) :
    |c * (a₁ / (2 * ρ)) + 4 * r ^ 2 * ((a₂ - a₁ / ρ) / (4 * ρ ^ 2))| ≤
      (c + 1) * B₁ * r⁻¹ + B₂
```

**`PhyslibAlpha.Hydrogen.exists_abs_laplacian_regBoundState_le`**, a lemma, [line 318](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L318).

> A bound `|Δψ_ε(y)| ≤ (A (1 + ‖y‖)^k₁ ‖y‖⁻¹ + C (1 + ‖y‖)^k₂) |P(y)|` away from the origin,
> uniform in `|ε| ≤ 1` (including the bound state itself at `ε = 0`).

```lean
lemma exists_abs_laplacian_regBoundState_le {d : ℕ} {κ : ℝ} (hκ : 0 ≤ κ) (N α : ℕ) {l : ℕ}
    {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l) :
    ∃ (A C : ℝ) (k₁ k₂ : ℕ), 0 ≤ A ∧ 0 ≤ C ∧ ∀ ε : ℝ, |ε| ≤ 1 → ∀ y : Space d, y ≠ 0 →
      |Δ (fun y => regG (radialFactor κ N α) ε (‖y‖ ^ 2) * toFun P y) y| ≤
        (A * (1 + ‖y‖) ^ k₁ * ‖y‖⁻¹ + C * (1 + ‖y‖) ^ k₂) * |toFun P y|
```

**`PhyslibAlpha.Hydrogen.ae_ne_zero_of_two_le`**, a lemma, [line 351](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L351).

> For `d ≥ 2`, almost every point of `Space d` is nonzero.

```lean
lemma ae_ne_zero_of_two_le {d : ℕ} (hd : 2 ≤ d) : ∀ᵐ y ∂(volume : Measure (Space d)), y ≠ 0
```

**`PhyslibAlpha.Hydrogen.integrable_laplacianBound_mul`**, a lemma, [line 358](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L358).

> The dominating function `‖y‖⁻¹ |A (1 + ‖y‖)^k₁ P(y)| ‖f(y)‖ + |C (1 + ‖y‖)^k₂ P(y)| ‖f(y)‖` of
> the Laplacians of the regularised bound states is integrable for `d ≥ 2`.

```lean
lemma integrable_laplacianBound_mul {d : ℕ} (hd : 2 ≤ d) (P : MvPolynomial (Fin d) ℝ)
    (A C : ℝ) (k₁ k₂ : ℕ) (f : 𝓢(Space d, ℂ)) :
    Integrable (fun y : Space d => ‖y‖⁻¹ * (|A * (1 + ‖y‖) ^ k₁ * toFun P y| * ‖f y‖) +
      |C * (1 + ‖y‖) ^ k₂ * toFun P y| * ‖f y‖)
```

**`PhyslibAlpha.Hydrogen.norm_mul_le_laplacianBound`**, a lemma, [line 379](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L379).

> A pointwise bound `|g(y)| ≤ (A (1 + ‖y‖)^k₁ ‖y‖⁻¹ + C (1 + ‖y‖)^k₂) |P(y)|` gives the bound of
> `g f` by the dominating function of `integrable_laplacianBound_mul`.

```lean
lemma norm_mul_le_laplacianBound {d : ℕ} {g : Space d → ℝ} {A C : ℝ} {k₁ k₂ : ℕ} (hA : 0 ≤ A)
    (hC : 0 ≤ C) (P : MvPolynomial (Fin d) ℝ) (f : 𝓢(Space d, ℂ)) {y : Space d}
    (hb : |g y| ≤ (A * (1 + ‖y‖) ^ k₁ * ‖y‖⁻¹ + C * (1 + ‖y‖) ^ k₂) * |toFun P y|) :
    ‖((g y : ℝ) : ℂ) * f y‖ ≤ ‖y‖⁻¹ * (|A * (1 + ‖y‖) ^ k₁ * toFun P y| * ‖f y‖) +
      |C * (1 + ‖y‖) ^ k₂ * toFun P y| * ‖f y‖
```

**`PhyslibAlpha.Hydrogen.tendsto_integral_regBoundState_mul_sum_deriv_deriv`**, a lemma, [line 394](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L394).

> Along a sequence `εₙ → 0` with `|εₙ| ≤ 1`,
> `∫ ψ_{εₙ} Σᵢ ∂ᵢ∂ᵢ f → ∫ ψ_0 Σᵢ ∂ᵢ∂ᵢ f`, by dominated convergence.

```lean
lemma tendsto_integral_regBoundState_mul_sum_deriv_deriv {d : ℕ} {κ : ℝ} (hκ : 0 ≤ κ) (N α : ℕ)
    (P : MvPolynomial (Fin d) ℝ) {εs : ℕ → ℝ} (hεs_le : ∀ n, |εs n| ≤ 1)
    (hεs : Filter.Tendsto εs Filter.atTop (nhds 0)) (f : 𝓢(Space d, ℂ)) :
    Filter.Tendsto (fun n => ∫ y, ((regG (radialFactor κ N α) (εs n) (‖y‖ ^ 2) * toFun P y : ℝ) :
        ℂ) * ∑ i, ∂[i] (∂[i] ⇑f) y) Filter.atTop
      (nhds (∫ y, ((regG (radialFactor κ N α) 0 (‖y‖ ^ 2) * toFun P y : ℝ) : ℂ) *
        ∑ i, ∂[i] (∂[i] ⇑f) y))
```

**`PhyslibAlpha.Hydrogen.tendsto_laplacian_regBoundState`**, a lemma, [line 438](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L438).

> Away from the origin, `Δψ_{εₙ}(y) → Δψ_0(y)` along a sequence `εₙ → 0`.

```lean
lemma tendsto_laplacian_regBoundState {d : ℕ} (κ : ℝ) (N α : ℕ) {l : ℕ}
    {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l) {εs : ℕ → ℝ}
    (hεs : Filter.Tendsto εs Filter.atTop (nhds 0)) {y : Space d} (hy : y ≠ 0) :
    Filter.Tendsto
      (fun n => Δ (fun y => regG (radialFactor κ N α) (εs n) (‖y‖ ^ 2) * toFun P y) y)
      Filter.atTop (nhds (Δ (fun y => regG (radialFactor κ N α) 0 (‖y‖ ^ 2) * toFun P y) y))
```

**`PhyslibAlpha.Hydrogen.tendsto_integral_laplacian_regBoundState_mul`**, a lemma, [line 464](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L464).

> Along a sequence `εₙ → 0` with `|εₙ| ≤ 1`, `∫ (Δψ_{εₙ}) f → ∫ (Δψ_0) f`, by dominated
> convergence with the bound `exists_abs_laplacian_regBoundState_le`.

```lean
lemma tendsto_integral_laplacian_regBoundState_mul {d : ℕ} (hd : 2 ≤ d) {κ : ℝ} (hκ : 0 ≤ κ)
    (N α : ℕ) {l : ℕ} {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l)
    {εs : ℕ → ℝ} (hεs_le : ∀ n, |εs n| ≤ 1) (hεs : Filter.Tendsto εs Filter.atTop (nhds 0))
    (f : 𝓢(Space d, ℂ)) :
    Filter.Tendsto (fun n => ∫ y, ((Δ (fun y => regG (radialFactor κ N α) (εs n) (‖y‖ ^ 2) *
        toFun P y) y : ℝ) : ℂ) * f y) Filter.atTop
      (nhds (∫ y, ((Δ (fun y => regG (radialFactor κ N α) 0 (‖y‖ ^ 2) * toFun P y) y : ℝ) :
        ℂ) * f y))
```

**`PhyslibAlpha.Hydrogen.integral_boundState_mul_sum_deriv_deriv`**, a lemma, [line 491](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L491).

> **Green's identity for the kinetic term**: `∫ ψ Σᵢ ∂ᵢ∂ᵢ f = ∫ (Δψ) f` for a bound state `ψ`,
> the limit `ε → 0` of `integral_regBoundState_mul_sum_deriv_deriv`.

```lean
lemma integral_boundState_mul_sum_deriv_deriv (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l)
    (f : 𝓢(Space d, ℂ)) :
    ∫ y, (boundState H N l (toFun P) y : ℂ) * ∑ i, ∂[i] (∂[i] ⇑f) y =
      ∫ y, ((Δ (boundState H N l (toFun P)) y : ℝ) : ℂ) * f y
```

**`PhyslibAlpha.Hydrogen.isPolyBounded_boundState`**, a lemma, [line 518](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L518).

> A hydrogen bound state is polynomially bounded.

```lean
lemma isPolyBounded_boundState (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k) (N l : ℕ)
    (P : MvPolynomial (Fin d) ℝ) : IsPolyBounded (boundState H N l (toFun P))
```

**`PhyslibAlpha.Hydrogen.integrable_boundState_mul_potential_mul`**, a lemma, [line 532](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L532).

> The Coulomb term `ψ V f` of a bound state `ψ` and a Schwartz map `f` is integrable.

```lean
lemma integrable_boundState_mul_potential_mul (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) (P : MvPolynomial (Fin d) ℝ) (f : 𝓢(Space d, ℂ)) :
    Integrable fun y => (boundState H N l (toFun P) y : ℂ) * ((H.potential y : ℂ) * f y)
```

**`PhyslibAlpha.Hydrogen.integrable_laplacian_boundState_mul`**, a lemma, [line 554](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L554).

> The kinetic term `(Δψ) f` of a bound state `ψ` and a Schwartz map `f` is integrable.

```lean
lemma integrable_laplacian_boundState_mul (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l)
    (f : 𝓢(Space d, ℂ)) :
    Integrable fun y => ((Δ (boundState H N l (toFun P)) y : ℝ) : ℂ) * f y
```

**`PhyslibAlpha.Hydrogen.integral_boundState_mul_hamiltonian`**, a lemma, [line 575](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L575).

> **Green's identity for a bound state.** Moving the Hamiltonian from a Schwartz map `f` onto
> the bound state `ψ`, which is smooth away from the nucleus:
> `∫ ψ (-ℏ²/(2m) Σᵢ ∂ᵢ∂ᵢ f + V f) = ∫ (-ℏ²/(2m) Δψ + V ψ) f`.

```lean
lemma integral_boundState_mul_hamiltonian (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l)
    (f : 𝓢(Space d, ℂ)) :
    ∫ y, (boundState H N l (toFun P) y : ℂ) *
        ((-((Constants.ℏ : ℝ) : ℂ) ^ 2 / (2 * H.m)) * ∑ i, ∂[i] (∂[i] ⇑f) y +
          (H.potential y : ℂ) * f y) =
      ∫ y, ((-((Constants.ℏ : ℝ) ^ 2 / (2 * H.m)) * Δ (boundState H N l (toFun P)) y +
          H.potential y * boundState H N l (toFun P) y : ℝ) : ℂ) * f y
```

**`PhyslibAlpha.Hydrogen.inner_boundStateHS_hamiltonianOperator`**, a lemma, [line 625](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L625).

> The weak eigenvalue equation `⟪E ψ, φ⟫ = ⟪ψ, H φ⟫` of a bound state `ψ` of the level `N + l`,
> for every `φ` in the domain of the Hamiltonian.

```lean
lemma inner_boundStateHS_hamiltonianOperator (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l)
    (φ : H.hamiltonianOperator.domain) :
    ⟪(H.energyLevel (N + l) : ℂ) • boundStateHS H hd hk N l P, (φ : SpaceDHilbertSpace d)⟫_ℂ =
      ⟪boundStateHS H hd hk N l P, H.hamiltonianOperator φ⟫_ℂ
```

## C. Eigenvectors of the adjoint Hamiltonian

**`PhyslibAlpha.Hydrogen.boundStateHS_mem_adjoint_domain`**, a lemma, [line 663](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L663).

```lean
lemma boundStateHS_mem_adjoint_domain (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l) :
    boundStateHS H hd hk N l P ∈ H.hamiltonianOperator†.domain
```

**`PhyslibAlpha.Hydrogen.adjoint_boundStateHS`**, a lemma, [line 671](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L671).

> The bound state of the level `N + l` is an eigenvector of the adjoint Hamiltonian with
> eigenvalue the Bohr energy `E_{N+l}`.

```lean
lemma adjoint_boundStateHS (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (N l : ℕ) {P : MvPolynomial (Fin d) ℝ} (hP : P ∈ harmonicSubmodule d l) :
    H.hamiltonianOperator† ⟨_, boundStateHS_mem_adjoint_domain H hd hk N l hP⟩ =
      (H.energyLevel (N + l) : ℂ) • boundStateHS H hd hk N l P
```

## D. The whole level

**`PhyslibAlpha.Hydrogen.boundStateMap_single`**, a lemma, [line 684](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L684).

```lean
lemma boundStateMap_single (H : HydrogenAtom d) (n : ℕ) (l : Fin (n + 1))
    (P : harmonicSubmodule d l) :
    boundStateMap H n (Pi.single l P) =
      boundState H (n - l) l (toFun (P : MvPolynomial (Fin d) ℝ))
```

**`PhyslibAlpha.Hydrogen.boundStateMapHS_single`**, a lemma, [line 696](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L696).

```lean
lemma boundStateMapHS_single (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k) (n : ℕ)
    (l : Fin (n + 1)) (P : harmonicSubmodule d l) :
    boundStateMapHS H hd hk n (Pi.single l P) =
      boundStateHS H hd hk (n - l) l (P : MvPolynomial (Fin d) ℝ)
```

**`PhyslibAlpha.Hydrogen.inner_boundStateMapHS_hamiltonianOperator`**, a lemma, [line 713](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L713).

> The weak eigenvalue equation `⟪E_n ψ, φ⟫ = ⟪ψ, H φ⟫` for every sum `ψ` of bound states of
> the level `n` and every `φ` in the domain of the Hamiltonian.

```lean
lemma inner_boundStateMapHS_hamiltonianOperator (H : HydrogenAtom d) (hd : 2 ≤ d)
    (hk : 0 < H.k) (n : ℕ) (Ps : (l : Fin (n + 1)) → harmonicSubmodule d l)
    (φ : H.hamiltonianOperator.domain) :
    ⟪(H.energyLevel n : ℂ) • boundStateMapHS H hd hk n Ps, (φ : SpaceDHilbertSpace d)⟫_ℂ =
      ⟪boundStateMapHS H hd hk n Ps, H.hamiltonianOperator φ⟫_ℂ
```

**`PhyslibAlpha.Hydrogen.boundStateMapHS_mem_adjoint_domain`**, a lemma, [line 725](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L725).

> The sums of bound states of one level lie in the domain of the adjoint Hamiltonian.

```lean
lemma boundStateMapHS_mem_adjoint_domain (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (n : ℕ) (Ps : (l : Fin (n + 1)) → harmonicSubmodule d l) :
    boundStateMapHS H hd hk n Ps ∈ H.hamiltonianOperator†.domain
```

**`PhyslibAlpha.Hydrogen.adjoint_boundStateMapHS`**, a lemma, [line 733](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L733).

> Every sum of bound states of the level `n` is an eigenvector of the adjoint Hamiltonian with
> eigenvalue `E_n`.

```lean
lemma adjoint_boundStateMapHS (H : HydrogenAtom d) (hd : 2 ≤ d) (hk : 0 < H.k)
    (n : ℕ) (Ps : (l : Fin (n + 1)) → harmonicSubmodule d l) :
    H.hamiltonianOperator† ⟨_, boundStateMapHS_mem_adjoint_domain H hd hk n Ps⟩ =
      (H.energyLevel n : ℂ) • boundStateMapHS H hd hk n Ps
```

**`PhyslibAlpha.Hydrogen.exists_finrank_eigenvectors_adjoint_three`**, a lemma, [line 742](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L742).

> In three dimensions the Bohr energy `E_n` is an eigenvalue of the adjoint Hamiltonian whose
> eigenvectors contain a real subspace of dimension `(n + 1)²`.

```lean
lemma exists_finrank_eigenvectors_adjoint_three (H : HydrogenAtom 3)
    (hk : 0 < H.k) (n : ℕ) :
    ∃ V : Submodule ℝ (SpaceDHilbertSpace 3), Module.finrank ℝ V = (n + 1) ^ 2 ∧
      ∀ v ∈ V, ∃ hv : v ∈ H.hamiltonianOperator†.domain,
        H.hamiltonianOperator† ⟨v, hv⟩ = (H.energyLevel n : ℂ) • v
```

**`PhyslibAlpha.Hydrogen.exists_finrank_eigenvectors_adjoint_three_complex`**, a lemma, [line 754](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean#L754).

> In three dimensions the Bohr energy `E_n` is an eigenvalue of the adjoint Hamiltonian of
> (complex) multiplicity at least `(n + 1)²`.

```lean
lemma exists_finrank_eigenvectors_adjoint_three_complex (H : HydrogenAtom 3)
    (hk : 0 < H.k) (n : ℕ) :
    ∃ V : Submodule ℂ (SpaceDHilbertSpace 3), Module.finrank ℂ V = (n + 1) ^ 2 ∧
      ∀ v ∈ V, ∃ hv : v ∈ H.hamiltonianOperator†.domain,
        H.hamiltonianOperator† ⟨v, hv⟩ = (H.energyLevel n : ℂ) • v
```

## Depends on

- [The hydrogen bound states in `L²`](boundstatesl2.md)
- [Green's identity and regularised radial functions](greenidentity.md)

## Sources

- [PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/QuantumMechanics/Hydrogen/BoundStatesAdjoint.lean)
