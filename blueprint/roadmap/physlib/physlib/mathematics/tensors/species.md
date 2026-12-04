---
declaration: module
origin: cited
lean: Tensor.Species, Tensor.Species.contr, Tensor.Species.contr_up, Tensor.Species.contr_down_tmul, Tensor.Species.contr_tmul_symm, Tensor.Species.contr_isPerfPair, Tensor.Species.toDual, Tensor.Species.toDual_apply
statement: formalized
proof: formalized
---

# Tensor species (Species)

The module `Physlib.Mathematics.Tensors.Species`, [Physlib/Mathematics/Tensors/Species.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean): 16 declarations, 16 with a docstring.

> A species is a kind of tensor, such as the real Lorentz tensors or the complex Lorentz tensors with
> Weyl spinor indices. It assigns a vector space to each index, says how the group acts on it, and
> says how an upper index contracts with a lower one.

## i. Overview

> Each index of a tensor has a color (`Color.lean`). A species assigns to each color a vector space
> with an action of the group `G`. For real Lorentz tensors in `1 + d` dimensions, `G` is the Lorentz
> group, the vector space of an upper index `v^μ` is `Lorentz.Vector d` and that of a lower index
> `α_μ` is `Lorentz.CoVector d`, and the two contract by `u^μ α_μ` (`Lorentz.Vector.contract`). A
> tensor `T^μ_ν` of this species is an element of `Lorentz.Vector d ⊗ Lorentz.CoVector d`.
>
> The vector spaces of a species are a family `V : Color K → Type`, and a species `S` stores
> - `S.rep c`, the action of `G` on `V c`, for each color `c`;
> - `S.pairing κ`, an invariant pairing `u ⊗ α ↦ u^μ α_μ` of `V ⟨κ, up⟩` with `V ⟨κ, down⟩`, for each
>   kind `κ`;
> - `S.isPerfPair κ`, the fact that this pairing is perfect.
>
> From the pairings the file derives
> - `S.contr c : V c ⊗ V c.dual → k`, the contraction of every color with its dual, which is the
>   pairing at `up` and the pairing with its factors swapped at `down`. A tensor contracts an index
>   of any color with an index of the dual color (A.1).
> - `S.toDual c : V c ≃ Module.Dual k (V c.dual)`, which reads a vector `u` as the linear form
>   `α ↦ u^μ α_μ`, so that Mathlib's linear algebra of dual spaces applies (B).
>
> `S.cast` moves a vector between the vector spaces of two colors that are equal by a proof (C).

## ii. Key results

> - `Species` : the representations of the colors and the pairing of each kind of a species.
> - `Species.contr` : the contraction `u^μ α_μ`, a perfect pairing, with
>   `Species.contr_invariant` : it is invariant, and `Species.contr_tmul_symm` : it is symmetric.
> - `Species.isReflexive`, `Species.finite` : the vector space of each color is reflexive and
>   finite-dimensional, by the perfect contraction.
> - `Species.toDual` : a vector as a linear form on the dual color, Mathlib's `Module.Dual`.
> - `Species.cast` : the cast of a vector along an equality of colors.

## iv. References

> There are no known references for the material in this module.

## A. Species

> The vector spaces are a parameter `V` of the structure, as the factors are for Mathlib's
> `PiTensorProduct`, so lemmas on `Lorentz.Vector d` apply unchanged to the vectors of the real
> Lorentz tensors.
>
> A species stores only the independent data, the pairing of each kind. The contraction at every
> color, its symmetry and its perfectness at `down` are derived (A.1).
>
> A vector and a covector have different types only when `V` gives their colors different types,
> as `Lorentz.Vector d` and `Lorentz.CoVector d` are. Then a vector is rejected where a covector is
> expected, and `T^{μν}` where `T^μ_ν` is expected.
>
> Implementation note. A concrete species, such as the real Lorentz tensors, is an `abbrev`, so that
> its operations are those of its vector spaces: its action at `.up` is `Lorentz.Vector.rep`. `simp`
> sees through the `abbrev`, so a general `simp` lemma marks the types it matches `no_index`, as
> `toDual_apply` does. Without it, `simp` skips the lemma at a concrete species with no error. The
> lemmas of a concrete species, such as its contraction, are fully applied, `no_index` and
> `simp low`: the general lemmas apply first, and the lemmas of the concrete species give the result
> in the names of its vector spaces. Through the unification hints of `Color.lean`, a lemma about
> `c` and `c.dual` applies at either color. A lemma whose conclusion does not mention `S`, such as
> `finite`, takes `S` explicitly.

**`Tensor.Species`**, a structure, [line 102](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L102).

> A tensor species on the vector spaces `V c` of the colors `c` gives a representation `rep c`
> of `G` on each, and for each kind `κ` the pairing `pairing κ` of `V ⟨κ, up⟩` with `V ⟨κ, down⟩`, an
> invariant perfect pairing.

```lean
structure Species (k : Type) [RCLike k] (G : Type) [Group G] (K : Type) (V : Color K → Type)
    [∀ c, AddCommGroup (V c)] [∀ c, Module k (V c)] where
  /-- The representation at an index of the color `c`. -/
  rep : (c : Color K) → Representation k G (V c)
  /-- The pairing `u ⊗ α ↦ u^μ α_μ` of the upper and lower spaces of the kind `κ`, invariant. -/
  pairing (κ : K) :
    ((rep ⟨κ, .up⟩).tprod (rep ⟨κ, .down⟩)).IntertwiningMap (Representation.trivial k G k)
  /-- The pairing is perfect. -/
  [isPerfPair : ∀ κ, (TensorProduct.curry (pairing κ).toLinearMap).IsPerfPair]
```

### A.1. The contraction of a color with its dual

> `S.contr ⟨κ, up⟩ (u ⊗ₜ α) = S.pairing κ (u ⊗ₜ α)` and
> `S.contr ⟨κ, down⟩ (α ⊗ₜ u) = S.pairing κ (u ⊗ₜ α)`. So the contraction is symmetric by definition,
> and perfect at `down` as the flip of the pairing.

**`Tensor.Species.contr`**, a def, [line 133](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L133).

> The contraction `u ⊗ α ↦ u^μ α_μ` of `V c` with `V c.dual`: the pairing at `⟨κ, up⟩`, and the
> pairing after `α ⊗ u ↦ u ⊗ α` at `⟨κ, down⟩`.

```lean
noncomputable def contr :
    (c : Color K) → ((S.rep c).tprod (S.rep c.dual)).IntertwiningMap (Representation.trivial k G k)
```

**`Tensor.Species.contr_up`**, a lemma, [line 140](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L140).

> The contraction at an upper color is the pairing. It is not a `simp` lemma, so that the `simp`
> lemmas on `S.contr` apply at written-out colors.

```lean
lemma contr_up (κ : K) : S.contr ⟨κ, .up⟩ = S.pairing κ
```

**`Tensor.Species.contr_down_tmul`**, a lemma, [line 143](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L143).

> The contraction at a lower color is the pairing with its factors swapped.

```lean
lemma contr_down_tmul (κ : K) (α : V ⟨κ, .down⟩) (u : V ⟨κ, .up⟩) :
    S.contr ⟨κ, .down⟩ (α ⊗ₜ u) = S.pairing κ (u ⊗ₜ α)
```

**`Tensor.Species.contr_tmul_symm`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L147).

> The contraction is symmetric, `u^μ α_μ = α_μ u^μ`.

```lean
lemma contr_tmul_symm : ∀ (c : Color K) (u : V c) (α : V c.dual),
    S.contr c (u ⊗ₜ α) = S.contr c.dual (α ⊗ₜ u)
```

**`Tensor.Species.contr_isPerfPair`**, an instance, [line 153](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L153).

> The contraction of every color is a perfect pairing.

```lean
instance contr_isPerfPair : ∀ c, (curry (S.contr c).toLinearMap).IsPerfPair
```

## B. The dual space

> `S.toDual c : V c ≃ Module.Dual k (V c.dual)` reads a vector `u` as the linear form `α ↦ u^μ α_μ`
> on the dual color. It is an equivalence because the contraction is perfect, and it commutes with
> the action of `G`. A Lorentz vector, for example, is the same as a linear form on covectors. So
> `u^μ α_μ` can be written `S.contr c (u ⊗ₜ α)` or `S.toDual c u α`. Lemmas use the first, which is
> what contracting two indices of a tensor produces (`toDual_apply`). The perfect contraction also
> makes each vector space reflexive and finite-dimensional.

**`Tensor.Species.toDual`**, a def, [line 171](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L171).

> A vector of the color `c` as a linear form on `c.dual`, `u ↦ (α ↦ u^μ α_μ)`.

```lean
noncomputable def toDual (c : Color K) : (S.rep c).Equiv (S.rep c.dual).dual
```

**`Tensor.Species.toDual_apply`**, a lemma, [line 176](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L176).

> `S.toDual c u α` is the contraction `u^μ α_μ`.

```lean
lemma toDual_apply (c : Color K) (u : V c) (α : V c.dual) :
    @DFunLike.coe _ _ _ _ (@DFunLike.coe (no_index _) _ _ _ (S.toDual c) u) α =
      S.contr c (u ⊗ₜ α)
```

**`Tensor.Species.contr_toDual_symm_tmul`**, a lemma, [line 183](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L183).

> Contracting the vector of a linear form `f` on `c.dual` with `α` gives `f α`.

```lean
lemma contr_toDual_symm_tmul (c : Color K) (f : Module.Dual k (V c.dual)) (α : V c.dual) :
    @DFunLike.coe (no_index _) (no_index _) _ _ (S.contr c)
      (no_index ((S.toDual c).symm f ⊗ₜ α)) = f α
```

**`Tensor.Species.contr_tmul_toDual_symm`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L191).

> Contracting `u` with the vector of a linear form `f` on `c` gives `f u`.

```lean
lemma contr_tmul_toDual_symm (c : Color K) (u : V c) (f : Module.Dual k (V c)) :
    @DFunLike.coe (no_index _) (no_index _) _ _ (S.contr c)
      (no_index (u ⊗ₜ (S.toDual c.dual).symm f)) = f u
```

**`Tensor.Species.contr_invariant`**, a lemma, [line 197](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L197).

> The contraction is invariant, `(Λu)^μ (Λα)_μ = u^μ α_μ` for every `Λ : G`.

```lean
lemma contr_invariant (c : Color K) (g : G) (x : V c) (y : V c.dual) :
    S.contr c (S.rep c g x ⊗ₜ[k] S.rep c.dual g y) = S.contr c (x ⊗ₜ[k] y)
```

**`Tensor.Species.contr_tmul_rep`**, a lemma, [line 202](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L202).

> Contracting `u` with `Λα` is contracting `Λ⁻¹u` with `α`.

```lean
lemma contr_tmul_rep (c : Color K) (g : G) (u : V c) (α : V c.dual) :
    S.contr c (u ⊗ₜ S.rep c.dual g α) = S.contr c (S.rep c g⁻¹ u ⊗ₜ α)
```

**`Tensor.Species.isReflexive`**, a lemma, [line 208](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L208).

> The vector space of a color is reflexive, by the perfect contraction with its dual.

```lean
lemma isReflexive (c : Color K) : Module.IsReflexive k (V c)
```

**`Tensor.Species.finite`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L213).

> The vector space of a color is finite-dimensional, as it is reflexive.

```lean
lemma finite (c : Color K) : Module.Finite k (V c)
```

## C. Casts

> `S.cast p` moves a vector from `V a` to `V a'` along a proof `p : a = a'`, for colors equal only
> by a hypothesis, such as `c i = .up` for an index `i` of a tensor. Colors equal by computation, such
> as `c.dual.dual` and `c`, need no cast.

**`Tensor.Species.cast`**, an abbrev, [line 231](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L231).

> Moving a vector along `a = a'`, `Representation.Equiv.cast` of the representations.

```lean
protected noncomputable abbrev cast {a a' : Color K} (p : a = a') : (S.rep a).Equiv (S.rep a')
```

**`Tensor.Species.cast_cast`**, a lemma, [line 235](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean#L235).

> Moving a vector along `a = a'` and then `a' = a''` is moving it along `a = a''`.

```lean
protected lemma cast_cast {a a' a'' : Color K} (p : a = a') (p' : a' = a'') (v : V a) :
    S.cast p' (S.cast p v) = S.cast (p.trans p') v
```

## Depends on

- [Constructions on representations](../formathlib/part-01/representation.md)
- [Colors of tensor indices](color.md)

## Sources

- [Physlib/Mathematics/Tensors/Species.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/Physlib/Mathematics/Tensors/Species.lean)
