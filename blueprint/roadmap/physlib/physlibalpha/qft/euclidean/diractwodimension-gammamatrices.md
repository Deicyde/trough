---
declaration: module
origin: cited
lean: Euclidean.DiracTwoDimension.gammaMatrix, Euclidean.DiracTwoDimension.gammaMatrix_toMatrix, Euclidean.DiracTwoDimension.gamma, Euclidean.DiracTwoDimension.gamma_toMatrix, Euclidean.DiracTwoDimension.gammaMatrix_eq_sum, Euclidean.DiracTwoDimension.gamma_toMatrix_conjTranspose, Euclidean.DiracTwoDimension.gammaMatrix_toMatrix_conjTranspose, Euclidean.DiracTwoDimension.gamma_anticomm
statement: formalized
proof: formalized
---

# Two-dimensional Euclidean gamma matrices

The module `PhyslibAlpha.QFT.Euclidean.DiracTwoDimension.GammaMatrices`, [PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean): 36 declarations, 36 with a docstring.

> Clifford multiplication, Euclidean gamma matrices, chirality operator, chiral projectors, trace
> identities, and the connection to the (1+1)-dimensional chiral Dirac Hamiltonian.

## i. Overview

> In two-dimensional Euclidean spacetime (`Space 2`), Clifford multiplication maps a real Euclidean
> vector `v` to a `ℂ`-linear endomorphism `gammaMatrix v` of `DiracTwoDimension`. In the chiral
> basis `chiralBasis`, the two basis gamma endomorphisms `gamma 0` and `gamma 1` are represented by
> the Hermitian Pauli matrices `σ1` and `-σ2` from `Physlib.Relativity.PauliMatrices.Basic`.
>
> We prove the Euclidean Clifford anticommutation relations
> `gamma μ * gamma ν + gamma ν * gamma μ = (2 * δ[μ,ν]) • 1` (using `KroneckerDelta`) and
> `gammaMatrix v * gammaMatrix w + gammaMatrix w * gammaMatrix v = (2 * inner ℝ v w) • 1`. Each
> basis gamma matrix is Hermitian, unitary, and traceless. The product of two basis gamma matrices
> obeys `(endomorphismEquivMatrix (gamma μ * gamma ν)).trace = 2 * δ[μ,ν]`.
>
> The chirality endomorphism `gamma5 = I • (gamma 0 * gamma 1)` has matrix `σ3` in `chiralBasis`.
> It squares to `1` and anticommutes with every `gammaMatrix v`. It also obeys the two-dimensional
> duality identity `gamma μ * gamma5 = I • ∑ ν, leviCivitaSymbol ![μ, ν] • gamma ν`. We define the
> complementary chiral projectors `positiveChiralProjector` and `negativeChiralProjector`. We prove
> that `vectorRepresentation` commutes with `gammaMatrix` and that `axialRepresentation` commutes
> with `gamma5`. Finally, we show that `I • endomorphismEquivMatrix (gamma 0 * gamma 1)` reproduces
> the chirality matrix `σ3` in `ConformalFieldTheory.TwistedFermion.diracHamiltonian`.

## ii. Key results

> - `DiracTwoDimension.gammaMatrix` : Clifford multiplication
>   `Space 2 →ₗ[ℝ] Module.End ℂ DiracTwoDimension`.
> - `DiracTwoDimension.gamma` : basis Euclidean gamma endomorphisms (`gamma 0` has matrix `σ1`,
>   `gamma 1` has matrix `-σ2`).
> - `DiracTwoDimension.gamma_anticomm`, `DiracTwoDimension.gammaMatrix_anticomm`,
>   `DiracTwoDimension.gammaMatrix_mul_self` : Euclidean Clifford anticommutation relations.
> - `DiracTwoDimension.gamma5`, `DiracTwoDimension.gamma5_mul_gamma`,
>   `DiracTwoDimension.gamma_mul_gamma5` : chirality operator and 2D Levi-Civita duality identity.
> - `DiracTwoDimension.positiveChiralProjector`, `DiracTwoDimension.negativeChiralProjector` :
>   complementary orthogonal idempotent projectors onto the two chiral components.
> - `DiracTwoDimension.trace_gamma_mul_gamma` : trace identity
>   `(endomorphismEquivMatrix (gamma μ * gamma ν)).trace = 2 * δ[μ,ν]`.
> - `DiracTwoDimension.vectorRepresentation_commute_gammaMatrix`,
>   `DiracTwoDimension.axialRepresentation_commute_gamma5` : U(1) equivariance properties.
> - `DiracTwoDimension.twistedFermion_diracHamiltonian_eq_gamma` : identification of the chirality
>   matrix in `TwistedFermion.diracHamiltonian` with
>   `I • endomorphismEquivMatrix (gamma 0 * gamma 1)`.

## iv. References

> * M. Stone, *Gamma matrices, Majorana fermions, and discrete symmetries in Minkowski and
>   Euclidean signature*, Section 2 (https://arxiv.org/pdf/2009.00518).
>   [ref: stone\_2020\_gamma\_matrices]

## A. Clifford multiplication and basis gamma matrices

> Clifford multiplication assigns to each vector `v : Space 2` the endomorphism of
> `DiracTwoDimension` whose matrix in `chiralBasis` is `v 0 • σ1 + v 1 • (-σ2)`.

**`Euclidean.DiracTwoDimension.gammaMatrix`**, a def, [line 96](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L96).

> Clifford multiplication by a two-dimensional Euclidean vector `v : Space 2`, represented in
> `chiralBasis` by `v 0 • σ1 + v 1 • (-σ2)`.

```lean
def gammaMatrix : Space 2 →ₗ[ℝ] Module.End ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.gammaMatrix_toMatrix`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L116).

> In `chiralBasis`, `gammaMatrix v` has matrix `(v 0 : ℂ) • σ1 + (v 1 : ℂ) • (-σ2)`.

```lean
lemma gammaMatrix_toMatrix (v : Space 2) :
    endomorphismEquivMatrix (gammaMatrix v) =
      ((v 0 : ℝ) : ℂ) • σ1 + ((v 1 : ℝ) : ℂ) • (-σ2)
```

**`Euclidean.DiracTwoDimension.gamma`**, a def, [line 122](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L122).

> The `μ`-th Euclidean gamma endomorphism `gamma μ = gammaMatrix (Space.basis μ)`.

```lean
def gamma (μ : Fin 2) : Module.End ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.gamma_toMatrix`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L127).

> In `chiralBasis`, `gamma 0` has matrix `σ1` and `gamma 1` has matrix `-σ2`.

```lean
lemma gamma_toMatrix (μ : Fin 2) :
    endomorphismEquivMatrix (gamma μ) =
      match μ with
      | 0 => σ1
      | 1 => -σ2
```

**`Euclidean.DiracTwoDimension.gammaMatrix_eq_sum`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L137).

> Clifford multiplication expands as `gammaMatrix v = ∑ μ : Fin 2, v μ • gamma μ`.

```lean
lemma gammaMatrix_eq_sum (v : Space 2) :
    gammaMatrix v = ∑ μ : Fin 2, v μ • gamma μ
```

**`Euclidean.DiracTwoDimension.gamma_toMatrix_conjTranspose`**, a lemma, [line 144](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L144).

> Each Euclidean gamma matrix is Hermitian in `chiralBasis`.

```lean
lemma gamma_toMatrix_conjTranspose (μ : Fin 2) :
    (endomorphismEquivMatrix (gamma μ))ᴴ = endomorphismEquivMatrix (gamma μ)
```

**`Euclidean.DiracTwoDimension.gammaMatrix_toMatrix_conjTranspose`**, a lemma, [line 151](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L151).

> Clifford multiplication by any real vector `v : Space 2` is Hermitian in `chiralBasis`.

```lean
lemma gammaMatrix_toMatrix_conjTranspose (v : Space 2) :
    (endomorphismEquivMatrix (gammaMatrix v))ᴴ = endomorphismEquivMatrix (gammaMatrix v)
```

## B. Euclidean Clifford anticommutation relations

> The basis gamma endomorphisms obey `gamma μ * gamma ν + gamma ν * gamma μ = (2 * δ[μ,ν]) • 1`.
> By linearity, Clifford multiplication by two Euclidean vectors `v, w : Space 2` anticommutes to
> `(2 * inner ℝ v w) • 1`, and `gammaMatrix v * gammaMatrix v = ‖v‖ ^ 2 • 1`.

**`Euclidean.DiracTwoDimension.gamma_anticomm`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L168).

> The Euclidean Clifford anticommutation relation
> `gamma μ * gamma ν + gamma ν * gamma μ = (2 * δ[μ,ν]) • 1`.

```lean
lemma gamma_anticomm (μ ν : Fin 2) :
    gamma μ * gamma ν + gamma ν * gamma μ =
      ((2 * δ[μ,ν] : ℕ) : ℂ) • (1 : Module.End ℂ DiracTwoDimension)
```

**`Euclidean.DiracTwoDimension.gamma_mul_self`**, a lemma, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L179).

> Every basis Euclidean gamma endomorphism squares to `1`.

```lean
lemma gamma_mul_self (μ : Fin 2) : gamma μ * gamma μ = 1
```

**`Euclidean.DiracTwoDimension.gamma_toMatrix_mem_unitary`**, a lemma, [line 186](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L186).

> Each basis Euclidean gamma matrix is unitary in `chiralBasis`.

```lean
lemma gamma_toMatrix_mem_unitary (μ : Fin 2) :
    endomorphismEquivMatrix (gamma μ) ∈ Matrix.unitaryGroup (Fin 2) ℂ
```

**`Euclidean.DiracTwoDimension.gamma_mul_gamma_of_ne`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L194).

> Distinct basis gamma endomorphisms anticommute: `gamma μ * gamma ν = -(gamma ν * gamma μ)`.

```lean
lemma gamma_mul_gamma_of_ne {μ ν : Fin 2} (h : μ ≠ ν) :
    gamma μ * gamma ν = -(gamma ν * gamma μ)
```

**`Euclidean.DiracTwoDimension.gammaMatrix_anticomm`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L202).

> Clifford multiplication obeys the Euclidean anticommutation relation
> `gammaMatrix v * gammaMatrix w + gammaMatrix w * gammaMatrix v = (2 * inner ℝ v w) • 1`.

```lean
lemma gammaMatrix_anticomm (v w : Space 2) :
    gammaMatrix v * gammaMatrix w + gammaMatrix w * gammaMatrix v =
      (2 * (inner ℝ v w : ℂ)) • (1 : Module.End ℂ DiracTwoDimension)
```

**`Euclidean.DiracTwoDimension.gammaMatrix_mul_self`**, a lemma, [line 214](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L214).

> Squaring `gammaMatrix v` gives `‖v‖ ^ 2 • 1`.

```lean
lemma gammaMatrix_mul_self (v : Space 2) :
    gammaMatrix v * gammaMatrix v =
      ((‖v‖ ^ 2 : ℝ) : ℂ) • (1 : Module.End ℂ DiracTwoDimension)
```

## C. Chirality and the Levi-Civita duality identity

> The two-dimensional chirality endomorphism `gamma5 = I • (gamma 0 * gamma 1)` has matrix `σ3` in
> `chiralBasis`. It satisfies the uniquely two-dimensional duality relation
> `gamma μ * gamma5 = I • ∑ ν, leviCivitaSymbol ![μ, ν] • gamma ν`.

**`Euclidean.DiracTwoDimension.gamma5`**, a def, [line 238](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L238).

> The chirality endomorphism `gamma5 = I • (gamma 0 * gamma 1)`.

```lean
def gamma5 : Module.End ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.gamma_zero_mul_gamma_one_toMatrix`**, a lemma, [line 242](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L242).

> In `chiralBasis`, the product `gamma 0 * gamma 1` has matrix `(-I) • σ3`.

```lean
lemma gamma_zero_mul_gamma_one_toMatrix :
    endomorphismEquivMatrix (gamma 0 * gamma 1) = (-I) • σ3
```

**`Euclidean.DiracTwoDimension.gamma5_toMatrix`**, a lemma, [line 250](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L250).

> In `chiralBasis`, `gamma5` has matrix `σ3`.

```lean
lemma gamma5_toMatrix : endomorphismEquivMatrix gamma5 = σ3
```

**`Euclidean.DiracTwoDimension.gamma5_toMatrix_conjTranspose`**, a lemma, [line 257](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L257).

> The chirality matrix is Hermitian in `chiralBasis`.

```lean
lemma gamma5_toMatrix_conjTranspose :
    (endomorphismEquivMatrix gamma5)ᴴ = endomorphismEquivMatrix gamma5
```

**`Euclidean.DiracTwoDimension.gamma5_mul_self`**, a lemma, [line 264](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L264).

> The chirality endomorphism squares to `1`.

```lean
lemma gamma5_mul_self : gamma5 * gamma5 = 1
```

**`Euclidean.DiracTwoDimension.gamma5_mul_gamma`**, a lemma, [line 270](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L270).

> The chirality endomorphism anticommutes with each basis gamma endomorphism:
> `gamma5 * gamma μ = -(gamma μ * gamma5)`.

```lean
lemma gamma5_mul_gamma (μ : Fin 2) : gamma5 * gamma μ = -(gamma μ * gamma5)
```

**`Euclidean.DiracTwoDimension.gamma5_mul_gammaMatrix`**, a lemma, [line 279](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L279).

> The chirality endomorphism anticommutes with Clifford multiplication by every `v : Space 2`:
> `gamma5 * gammaMatrix v = -(gammaMatrix v * gamma5)`.

```lean
lemma gamma5_mul_gammaMatrix (v : Space 2) :
    gamma5 * gammaMatrix v = -(gammaMatrix v * gamma5)
```

**`Euclidean.DiracTwoDimension.gamma_mul_gamma5`**, a lemma, [line 287](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L287).

> The two-dimensional Euclidean chirality duality identity:
> `gamma μ * gamma5 = I • ∑ ν : Fin 2, (leviCivitaSymbol ![μ, ν] : ℂ) • gamma ν`.

```lean
lemma gamma_mul_gamma5 (μ : Fin 2) :
    gamma μ * gamma5 = I • ∑ ν : Fin 2, (leviCivitaSymbol ![μ, ν] : ℂ) • gamma ν
```

## D. Chiral projectors

> The operators `(1 + gamma5) / 2` and `(1 - gamma5) / 2` project `DiracTwoDimension` onto its
> positive-chirality and negative-chirality subspaces.

**`Euclidean.DiracTwoDimension.positiveChiralProjector`**, a def, [line 316](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L316).

> The projector `(1 + gamma5) / 2` onto the positive-chirality subspace (`gamma5 = +1`).

```lean
def positiveChiralProjector : Module.End ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.negativeChiralProjector`**, a def, [line 320](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L320).

> The projector `(1 - gamma5) / 2` onto the negative-chirality subspace (`gamma5 = -1`).

```lean
def negativeChiralProjector : Module.End ℂ DiracTwoDimension
```

**`Euclidean.DiracTwoDimension.positiveChiralProjector_toMatrix`**, a lemma, [line 325](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L325).

> In `chiralBasis`, `positiveChiralProjector` has matrix `diagonal ![1, 0]`.

```lean
lemma positiveChiralProjector_toMatrix :
    endomorphismEquivMatrix positiveChiralProjector = Matrix.diagonal ![1, 0]
```

**`Euclidean.DiracTwoDimension.negativeChiralProjector_toMatrix`**, a lemma, [line 333](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L333).

> In `chiralBasis`, `negativeChiralProjector` has matrix `diagonal ![0, 1]`.

```lean
lemma negativeChiralProjector_toMatrix :
    endomorphismEquivMatrix negativeChiralProjector = Matrix.diagonal ![0, 1]
```

**`Euclidean.DiracTwoDimension.positiveChiralProjector_mul_self`**, a lemma, [line 341](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L341).

> The positive chiral projector is idempotent.

```lean
lemma positiveChiralProjector_mul_self :
    positiveChiralProjector * positiveChiralProjector = positiveChiralProjector
```

**`Euclidean.DiracTwoDimension.negativeChiralProjector_mul_self`**, a lemma, [line 350](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L350).

> The negative chiral projector is idempotent.

```lean
lemma negativeChiralProjector_mul_self :
    negativeChiralProjector * negativeChiralProjector = negativeChiralProjector
```

**`Euclidean.DiracTwoDimension.positiveChiralProjector_mul_negativeChiralProjector`**, a lemma, [line 359](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L359).

> The positive and negative chiral projectors are orthogonal.

```lean
lemma positiveChiralProjector_mul_negativeChiralProjector :
    positiveChiralProjector * negativeChiralProjector = 0
```

**`Euclidean.DiracTwoDimension.negativeChiralProjector_mul_positiveChiralProjector`**, a lemma, [line 369](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L369).

> The negative and positive chiral projectors are orthogonal.

```lean
lemma negativeChiralProjector_mul_positiveChiralProjector :
    negativeChiralProjector * positiveChiralProjector = 0
```

**`Euclidean.DiracTwoDimension.positiveChiralProjector_add_negativeChiralProjector`**, a lemma, [line 379](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L379).

> The two chiral projectors sum to the identity endomorphism.

```lean
lemma positiveChiralProjector_add_negativeChiralProjector :
    positiveChiralProjector + negativeChiralProjector = 1
```

## E. Trace identities, U(1) equivariance, and link to TwistedFermion

> We prove the standard two-dimensional trace identities, verify that `vectorRepresentation`
> commutes with Clifford multiplication, and relate `gamma 0 * gamma 1` directly to the chirality
> matrix `σ3` appearing in `ConformalFieldTheory.TwistedFermion.diracHamiltonian`.

**`Euclidean.DiracTwoDimension.trace_gamma`**, a lemma, [line 397](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L397).

> Each basis Euclidean gamma matrix is traceless.

```lean
lemma trace_gamma (μ : Fin 2) : (endomorphismEquivMatrix (gamma μ)).trace = 0
```

**`Euclidean.DiracTwoDimension.trace_gamma5`**, a lemma, [line 403](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L403).

> The chirality matrix `gamma5` is traceless.

```lean
lemma trace_gamma5 : (endomorphismEquivMatrix gamma5).trace = 0
```

**`Euclidean.DiracTwoDimension.trace_gamma_mul_gamma`**, a lemma, [line 408](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L408).

> Trace of the product of two basis Euclidean gamma matrices:
> `(endomorphismEquivMatrix (gamma μ * gamma ν)).trace = 2 * δ[μ,ν]`.

```lean
lemma trace_gamma_mul_gamma (μ ν : Fin 2) :
    (endomorphismEquivMatrix (gamma μ * gamma ν)).trace = ((2 * δ[μ,ν] : ℕ) : ℂ)
```

**`Euclidean.DiracTwoDimension.vectorRepresentation_commute_gammaMatrix`**, a lemma, [line 415](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L415).

> Global vector U(1) transformations commute with Clifford multiplication by any `v : Space 2`.

```lean
lemma vectorRepresentation_commute_gammaMatrix (g : GlobalGaugeGroup.U1.toSubgroup)
    (v : Space 2) :
    vectorRepresentation g * gammaMatrix v = gammaMatrix v * vectorRepresentation g
```

**`Euclidean.DiracTwoDimension.axialRepresentation_commute_gamma5`**, a lemma, [line 423](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L423).

> Global axial U(1) transformations commute with the chirality operator `gamma5`.

```lean
lemma axialRepresentation_commute_gamma5 (g : GlobalGaugeGroup.U1.toSubgroup) :
    axialRepresentation g * gamma5 = gamma5 * axialRepresentation g
```

**`Euclidean.DiracTwoDimension.twistedFermion_diracHamiltonian_eq_gamma`**, a lemma, [line 433](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean#L433).

> The chirality matrix `σ3` in `ConformalFieldTheory.TwistedFermion.diracHamiltonian` equals
> `endomorphismEquivMatrix gamma5 = I • endomorphismEquivMatrix (gamma 0 * gamma 1)`.

```lean
lemma twistedFermion_diracHamiltonian_eq_gamma (c : SpeedOfLight) (ψ : ℝ → Fin 2 → ℂ) :
    ConformalFieldTheory.TwistedFermion.diracHamiltonian c ψ =
      fun x => ((c : ℝ) : ℂ) •
        ((I • endomorphismEquivMatrix (gamma 0 * gamma 1)) *ᵥ
          fun s => QuantumMechanics.OneDimension.momentumOperator (fun y => ψ y s) x)
```

## Depends on

- [The structure of a module on Space](../../../physlib/spaceandtime/space/part-01/module.md)
- [Twisted free Dirac fermion on a circle](../conformalfieldtheory/twistedfermion-basic.md)
- [Two-dimensional Euclidean Dirac spinors](diractwodimension-basic.md)

## Sources

- [PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/PhyslibAlpha/QFT/Euclidean/DiracTwoDimension/GammaMatrices.lean)
