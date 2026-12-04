---
declaration: module
origin: cited
lean: Representation.piTprod, Representation.piTprod_apply, Representation.piTprod_tprod, Representation.IntertwiningMap.flip, Representation.IntertwiningMap.flip_tmul, Representation.IntertwiningMap.curry_flip, Representation.IntertwiningMap.toDualEquiv, Representation.Equiv.cast
statement: formalized
proof: formalized
---

# Constructions on representations

The module `Physlib.Mathematics.ForMathlib.Representation`, [Physlib/Mathematics/ForMathlib/Representation.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean): 9 declarations, 9 with a docstring.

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
> An invariant perfect pairing of `ρ` with `σ` gives an equivalence of `ρ` with the dual of `σ`,
> `IntertwiningMap.toDualEquiv` (B). For Lorentz vectors and covectors it reads `u^μ` as the linear
> form `α_μ ↦ u^μ α_μ`.
>
> For a family of representations `ρ i`, an equality `i = j` moves a vector of `M i` to `M j` without
> changing it, `Representation.Equiv.cast` (C).

## ii. Key results

> - `Representation.piTprod` : the representation on `⨂[k] i, M i` of a family of representations.
> - `Representation.IntertwiningMap.flip` : an intertwining map on `ρ ⊗ σ` as one on `σ ⊗ ρ`.
> - `Representation.IntertwiningMap.toDualEquiv` : an invariant perfect pairing as an equivalence
>   with a dual representation.
> - `Representation.Equiv.cast` : Mathlib's `LinearEquiv.cast` as an equivalence of representations.

## iv. References

> None.

## A. The representation on a tensor product of a family

> `piTprod ρ` transforms each factor by its own representation.

**`Representation.piTprod`**, a def, [line 76](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L76).

> `piTprod ρ` is the representation `g ↦ ⨂ i, ρ i g` on `⨂[k] i, M i`. Each `g` acts on every
> factor at once.

```lean
def piTprod (ρ : Π i, Representation k G (M i)) : Representation k G (⨂[k] i, M i)
```

**`Representation.piTprod_apply`**, a lemma, [line 80](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L80).

> `piTprod ρ g` is Mathlib's `PiTensorProduct.map` of the `ρ i g`.

```lean
lemma piTprod_apply (ρ : Π i, Representation k G (M i)) (g : G) :
    piTprod ρ g = PiTensorProduct.map fun i => ρ i g
```

**`Representation.piTprod_tprod`**, a lemma, [line 86](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L86).

> On a pure tensor, `piTprod ρ g` acts by `ρ i g` on the vector at each index `i`.

```lean
lemma piTprod_tprod (ρ : Π i, Representation k G (M i)) (g : G) (m : Π i, M i) :
    piTprod ρ g (⨂ₜ[k] i, m i) = ⨂ₜ[k] i, ρ i g (m i)
```

## B. Invariant pairings

> `B.flip` swaps the two factors of an invariant map `B` on `ρ ⊗ σ`. An invariant perfect pairing `B`
> of `ρ` with `σ` reads a vector of `ρ` as a linear form on `σ`, `B.toDualEquiv`. For the pairing
> `u^μ α_μ` of Lorentz vectors with covectors, it sends `u^μ` to the linear form `α_μ ↦ u^μ α_μ`.

**`Representation.IntertwiningMap.flip`**, a def, [line 110](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L110).

> The intertwining map `B` with the two factors of its tensor product swapped,
> `w ⊗ v ↦ B (v ⊗ w)`.

```lean
noncomputable def IntertwiningMap.flip (B : (ρ.tprod σ).IntertwiningMap τ) :
    (σ.tprod ρ).IntertwiningMap τ
```

**`Representation.IntertwiningMap.flip_tmul`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L116).

> `B.flip (w ⊗ v)` is `B (v ⊗ w)`.

```lean
lemma IntertwiningMap.flip_tmul (B : (ρ.tprod σ).IntertwiningMap τ) (w : W) (v : V) :
    B.flip (w ⊗ₜ v) = B (v ⊗ₜ w)
```

**`Representation.IntertwiningMap.curry_flip`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L121).

> Currying `B.flip` gives the flip of the curried `B`.

```lean
lemma IntertwiningMap.curry_flip (B : (ρ.tprod σ).IntertwiningMap (trivial k G k)) :
    TensorProduct.curry B.flip.toLinearMap = (TensorProduct.curry B.toLinearMap).flip
```

**`Representation.IntertwiningMap.toDualEquiv`**, a def, [line 127](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L127).

> A perfect pairing `B` of `ρ` with `σ`, invariant under `G`, as the equivalence
> `v ↦ (w ↦ B (v ⊗ w))` of `ρ` with the dual of `σ`.

```lean
noncomputable def IntertwiningMap.toDualEquiv (B : (ρ.tprod σ).IntertwiningMap (trivial k G k))
    [(TensorProduct.curry B.toLinearMap).IsPerfPair] : ρ.Equiv σ.dual
```

## C. Moving a vector along an equality of indices

> For a family of representations `ρ i`, an equality `i = j` gives an equivalence of `ρ i` with
> `ρ j`, Mathlib's `LinearEquiv.cast` with the actions kept.

**`Representation.Equiv.cast`**, a def, [line 153](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L153).

> `Representation.Equiv.cast ρ h` is Mathlib's `LinearEquiv.cast h` as an equivalence of the
> representations `ρ i` and `ρ j` of a family, for `h : i = j`.

```lean
protected def Equiv.cast (ρ : Π i, Representation k G (M i)) {i j : ι} (h : i = j) :
    (ρ i).Equiv (ρ j)
```

**`Representation.Equiv.cast_apply`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean#L159).

> `Representation.Equiv.cast ρ h` is Mathlib's `cast` of the vector.

```lean
lemma Equiv.cast_apply (ρ : Π i, Representation k G (M i)) {i j : ι} (h : i = j) (x : M i) :
    Representation.Equiv.cast ρ h x = cast (congrArg M h) x
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/Representation.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/ForMathlib/Representation.lean)
