---
declaration: module
origin: cited
lean: QuantumMechanics.momentumCLM, QuantumMechanics.momentumCLM_apply_fun, QuantumMechanics.momentumCLM_apply, QuantumMechanics.momentumOperator, QuantumMechanics.momentumOperator_apply, QuantumMechanics.momentumOperator_apply_ae, QuantumMechanics.momentumOperator_range, QuantumMechanics.momentumOperator_hasDenseDomain
statement: formalized
proof: formalized
---

# Momentum operators

The module `Physlib.QuantumMechanics.Operators.SpaceD.Momentum`, [Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean): 15 declarations, 5 with a docstring.

## i. Overview

> In this module we introduce several momentum operators for quantum mechanics on `Space d`.

## ii. Key results

> Definitions:
> - `momentumCLM` : (components of) the momentum vector operator acting on Schwartz maps
>     `𝓢(Space d, ℂ)` as `-iℏ∂ᵢ`.
> - `momentumOperator` : a symmetric unbounded operator acting on the Schwartz submodule
>     of the Hilbert space `SpaceDHilbertSpace d`.
>
> Results:
> - `integral_mul_momentumCLM` : integration by parts of `momentumCLM` against a function of
>     temperate growth.
>
> Notation:
> - `𝐩` for `momentumOperator`

## iv. References

> * None.

## A. Momentum vector operator

**`QuantumMechanics.momentumCLM`**, a def, [line 69](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L69).

> Component `i` of the momentum operator is the continuous linear map
> from `𝓢(Space d, ℂ)` to itself which maps `ψ` to `-iℏ ∂ᵢψ`.

```lean
def momentumCLM : 𝓢(Space d, ℂ) →L[ℂ] 𝓢(Space d, ℂ)
```

**`QuantumMechanics.momentumCLM_apply_fun`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L79).

```lean
lemma momentumCLM_apply_fun (ψ : 𝓢(Space d, ℂ)) : 𝐩 i ψ = (-I * ℏ) • ∂[i] ψ
```

**`QuantumMechanics.momentumCLM_apply`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L82).

```lean
lemma momentumCLM_apply (ψ : 𝓢(Space d, ℂ)) (x : Space d) : 𝐩 i ψ x = -I * ℏ * ∂[i] ψ x
```

## B. Unbounded momentum vector operator

**`QuantumMechanics.momentumOperator`**, a def, [line 97](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L97).

> The momentum operator as a LinearPMap with domain the Schwartz submodule.

```lean
def momentumOperator : SpaceDHilbertSpace d →ₗ.[ℂ] SpaceDHilbertSpace d
```

**`QuantumMechanics.momentumOperator_apply`**, a lemma, [line 104](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L104).

```lean
lemma momentumOperator_apply (ψ : SchwartzSubmodule d) :
    𝓟 i ψ = schwartzEquiv volume (𝐩 i ((schwartzEquiv volume).symm ψ))
```

**`QuantumMechanics.momentumOperator_apply_ae`**, a lemma, [line 107](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L107).

```lean
lemma momentumOperator_apply_ae (ψ : SchwartzSubmodule d) :
    𝓟 i ψ =ᵐ[volume] 𝐩 i ((schwartzEquiv volume).symm ψ)
```

**`QuantumMechanics.momentumOperator_range`**, a lemma, [line 111](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L111).

```lean
lemma momentumOperator_range (ψ : SchwartzSubmodule d) : 𝓟 i ψ ∈ SchwartzSubmodule d
```

**`QuantumMechanics.momentumOperator_hasDenseDomain`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L114).

```lean
lemma momentumOperator_hasDenseDomain : (𝓟 i).HasDenseDomain
```

**`QuantumMechanics.momentumOperator_isSymmetric`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L116).

```lean
lemma momentumOperator_isSymmetric : (𝓟 i).IsSymmetric
```

**`QuantumMechanics.momentumCLM_inner`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L147).

> The momentum operator is symmetric on Schwartz maps, in terms of `momentumCLM`.

```lean
lemma momentumCLM_inner (f g : 𝓢(Space d, ℂ)) :
    ⟪(schwartzEquiv volume (𝐩 i f) : SpaceDHilbertSpace d), schwartzEquiv volume g⟫_ℂ
      = ⟪(schwartzEquiv volume f : SpaceDHilbertSpace d), schwartzEquiv volume (𝐩 i g)⟫_ℂ
```

**`QuantumMechanics.momentumOperator_isUnbounded`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L154).

```lean
lemma momentumOperator_isUnbounded : (𝓟 i).IsUnbounded
```

**`QuantumMechanics.momentumSqOperator`**, a def, [line 160](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L160).

> The square of the momentum operator.

```lean
def momentumSqOperator : SpaceDHilbertSpace d →ₗ.[ℂ] SpaceDHilbertSpace d
```

**`QuantumMechanics.momentumSqOperator_eq`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L163).

```lean
lemma momentumSqOperator_eq :
    momentumSqOperator (d := d) = sum fun i ↦ (𝓟 i).comp (𝓟 i) (momentumOperator_range i)
```

**`QuantumMechanics.momentumSqOperator_domain_eq`**, a lemma, [line 166](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L166).

```lean
lemma momentumSqOperator_domain_eq : momentumSqOperator.domain = SchwartzSubmodule d
```

## C. Integration by parts against functions of temperate growth

**`QuantumMechanics.integral_mul_momentumCLM`**, a lemma, [line 182](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean#L182).

> For a function `g` of temperate growth and a Schwartz map `ψ`,
> `∫ g (𝐩ᵢ ψ) = iℏ ∫ (∂ᵢ g) ψ`.

```lean
lemma integral_mul_momentumCLM {g : Space d → ℂ} (hg : g.HasTemperateGrowth)
    (ψ : 𝓢(Space d, ℂ)) :
    ∫ x, g x * 𝐩 i ψ x = I * ℏ * ∫ x, ∂[i] g x * ψ x
```

## Depends on

- [Schwartz submodule](../../hilbertspaces/spaced/schwartzsubmodule.md)
- [Symmetric operators](symmetric.md)
- [Planck's constant](../../planckconstant.md)
- [Derivatives on Space](../../../spaceandtime/space/part-01/derivatives-basic.md)

## Proof depends on

- [Integration by parts on space](../../../spaceandtime/space/part-02/integrals-integrationbyparts.md)

## Sources

- [Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/QuantumMechanics/Operators/SpaceD/Momentum.lean)
