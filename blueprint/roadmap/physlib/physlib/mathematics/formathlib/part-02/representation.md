---
declaration: module
origin: cited
lean: Representation.piTprod, Representation.piTprod_apply, Representation.piTprod_tprod, Representation.Equiv.ofPerfPair, Representation.Equiv.cast, Representation.Equiv.cast_apply
statement: formalized
proof: formalized
---

# Constructions on representations

The module `Physlib.Mathematics.ForMathlib.Representation`, [Physlib/Mathematics/ForMathlib/Representation.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean): 6 declarations, 6 with a docstring.

> The tensor product of a family of representations, invariant pairings, and the cast along an
> equality of indices.

## i. Overview

> `piTprod ρ` is the representation of a monoid `G` on the tensor product `⨂[k] i, M i` of a family
> of representations `ρ i` on the `k`-modules `M i`. An element `g` of `G` acts by `ρ i g` on every
> factor at once. Mathlib has this for two factors, `Representation.tprod`.
>
> For a Lorentz tensor `T^μ_ν` the two factors are the vectors, where a Lorentz transformation `Λ`
> acts by `v^μ ↦ Λ^μ_σ v^σ`, and the covectors, where it acts by `α_ν ↦ α_τ (Λ⁻¹)^τ_ν`. Then
> `piTprod ρ Λ` sends the pure tensor `v ⊗ α` to `Λv ⊗ Λα` (`piTprod_tprod`), so
> `(ΛT)^μ_ν = Λ^μ_σ (Λ⁻¹)^τ_ν T^σ_τ`.
>
> `Representation.Equiv.ofPerfPair` is the equivalence of `ρ` with the representation on the linear
> forms on `W`, `σ.dual`, given by a perfect pairing of `ρ` with `σ` that is invariant under `G` (B).
> For Lorentz vectors and covectors it reads `u^μ` as the linear form `α_μ ↦ u^μ α_μ`.
>
> `Representation.Equiv.cast` moves a vector of `M i` to `M j` without changing it, for a family of
> representations `ρ i` and an equality `i = j` (C).

## ii. Key results

> - `Representation.piTprod` : the representation on `⨂[k] i, M i` of a family of representations.
> - `Representation.Equiv.ofPerfPair` : an invariant perfect pairing as an equivalence with a dual
>   representation.
> - `Representation.Equiv.cast` : Mathlib's `LinearEquiv.cast` as an equivalence of representations.

## iv. References

> None.

## A. The representation on a tensor product of a family

> `piTprod ρ` transforms each factor by its own representation.

**`Representation.piTprod`**, a def, [line 75](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean#L75).

> `piTprod ρ` is the representation `g ↦ ⨂ i, ρ i g` on `⨂[k] i, M i`. Each `g` acts on every
> factor at once.

```lean
def piTprod (ρ : Π i, Representation k G (M i)) : Representation k G (⨂[k] i, M i)
```

**`Representation.piTprod_apply`**, a lemma, [line 79](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean#L79).

> `piTprod ρ g` is Mathlib's `PiTensorProduct.map` of the `ρ i g`.

```lean
lemma piTprod_apply (ρ : Π i, Representation k G (M i)) (g : G) :
    piTprod ρ g = PiTensorProduct.map fun i => ρ i g
```

**`Representation.piTprod_tprod`**, a lemma, [line 85](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean#L85).

> On a pure tensor, `piTprod ρ g` acts by `ρ i g` on the vector at each index `i`.

```lean
lemma piTprod_tprod (ρ : Π i, Representation k G (M i)) (g : G) (m : Π i, M i) :
    piTprod ρ g (⨂ₜ[k] i, m i) = ⨂ₜ[k] i, ρ i g (m i)
```

## B. Invariant pairings

> A perfect pairing `B` of `ρ` with `σ`, invariant under `G`, reads a vector of `ρ` as a linear form
> on `σ`, `Representation.Equiv.ofPerfPair B hB`. For the pairing `u^μ α_μ` of Lorentz vectors with
> covectors, it sends `u^μ` to the linear form `α_μ ↦ u^μ α_μ`.

**`Representation.Equiv.ofPerfPair`**, a def, [line 108](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean#L108).

> A perfect pairing `B` of `ρ` with `σ`, invariant under `G`, as the equivalence
> `v ↦ (w ↦ B v w)` of `ρ` with `σ.dual`, the representation on the linear forms on `W`.

```lean
noncomputable def Equiv.ofPerfPair (B : V →ₗ[k] W →ₗ[k] k) [B.IsPerfPair]
    (hB : ∀ g v w, B (ρ g v) (σ g w) = B v w) : ρ.Equiv σ.dual
```

## C. Moving a vector along an equality of indices

> For a family of representations `ρ i`, an equality `i = j` gives an equivalence of `ρ i` with
> `ρ j`, Mathlib's `LinearEquiv.cast` with the actions kept.

**`Representation.Equiv.cast`**, a def, [line 131](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean#L131).

> `Representation.Equiv.cast ρ h` is Mathlib's `LinearEquiv.cast h` as an equivalence of the
> representations `ρ i` and `ρ j` of a family, for `h : i = j`.

```lean
protected def Equiv.cast (ρ : Π i, Representation k G (M i)) {i j : ι} (h : i = j) :
    (ρ i).Equiv (ρ j)
```

**`Representation.Equiv.cast_apply`**, a lemma, [line 137](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean#L137).

> `Representation.Equiv.cast ρ h` is Mathlib's `cast` of the vector.

```lean
lemma Equiv.cast_apply (ρ : Π i, Representation k G (M i)) {i j : ι} (h : i = j) (x : M i) :
    Representation.Equiv.cast ρ h x = cast (congrArg M h) x
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/Representation.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/ForMathlib/Representation.lean)
