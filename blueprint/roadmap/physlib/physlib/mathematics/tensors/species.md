---
declaration: module
origin: cited
lean: Tensor.Species, Tensor.Species.contr, Tensor.Species.contr_up, Tensor.Species.contr_down, Tensor.Species.contr_symm, Tensor.Species.contr_isPerfPair, Tensor.Species.contr_invariant, Tensor.Species.contr_rep
statement: formalized
proof: formalized
---

# Tensor species (Species)

The module `Physlib.Mathematics.Tensors.Species`, [Physlib/Mathematics/Tensors/Species.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean): 16 declarations, 16 with a docstring.

> A species is a kind of tensor, such as the real Lorentz tensors or the complex Lorentz tensors with
> Weyl spinor indices. It assigns a vector space to each index, says how the group acts on it, and
> says how an upper index contracts with a lower one.

## i. Overview

> Each index of a tensor has a color (`Color.lean`). A species assigns to each color a vector space
> with an action of the group `G`, and a contraction of upper with lower indices. It takes existing
> vector spaces, actions and contractions as they are, so their lemmas apply to its tensors.
>
> For real Lorentz tensors in `1 + d` dimensions, `G` is the Lorentz group. An upper index `v^μ` lives
> in `Lorentz.Vector d`, with the action `Lorentz.Vector.rep`, and a lower index `α_μ` in
> `Lorentz.CoVector d`, with `Lorentz.CoVector.rep`. They contract by `u^μ α_μ`, which is
> `Lorentz.Vector.contract`. A tensor `T^μ_ν` of this species is an element of
> `Lorentz.Vector d ⊗ Lorentz.CoVector d`.
>
> The vector spaces of a species are a family `V : Color K → Type`, and a species `S` stores
> - `S.rep c`, the action of `G` on `V c`, for each color `c`;
> - `S.pairing κ`, an invariant pairing `u ⊗ α ↦ u^μ α_μ` of `V ⟨κ, up⟩` with `V ⟨κ, down⟩`, for each
>   kind `κ`;
> - `S.isPerfPair κ`, the fact that this pairing is perfect.
>
> From the pairings the file derives
> - `S.contr c : V c →ₗ[k] V c.dual →ₗ[k] k`, the contraction of every color with its dual,
>   `S.contr c u α = u^μ α_μ`. It is the pairing with its two arguments separated, a bilinear map.
>   At `down` the two arguments are swapped (B).
> - `S.toDual c : V c ≃ Module.Dual k (V c.dual)`, which reads a vector `u` as the linear form
>   `α ↦ u^μ α_μ`, so that Mathlib's linear algebra of dual spaces applies (C).
>
> `S.cast` moves a vector between the vector spaces of two colors that are equal by a proof (D).

## ii. Key results

> - `Species` : the representations of the colors and the pairing of each kind of a species.
> - `Species.contr` : the contraction `u^μ α_μ` of every color with its dual, a bilinear map.
> - `Species.contr_isPerfPair` : the contraction is a perfect pairing.
> - `Species.contr_invariant` : the contraction is invariant under the action of `G`.
> - `Species.contr_symm` : the contraction is symmetric, `u^μ α_μ = α_μ u^μ`.
> - `Species.isReflexive`, `Species.finite` : the vector space of each color is reflexive and
>   finite-dimensional, by the perfect contraction.
> - `Species.toDual` : a vector as a linear form on the dual color, Mathlib's `Module.Dual`.
> - `Species.cast` : the cast of a vector along an equality of colors.

## iv. References

> There are no known references for the material in this module.

## A. Species

> The vector spaces are a parameter `V`, and `pairing` has the type of the existing contractions.
> As `Lorentz.Vector d` and `Lorentz.CoVector d` differ, a covector is rejected where a vector is
> expected.

**`Tensor.Species`**, a structure, [line 90](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L90).

> A tensor species gives a representation of `G` on `V c` for each color `c`, and an invariant
> perfect pairing of the upper and lower spaces of each kind.

```lean
structure Species (k : Type) [RCLike k] (G : Type) [Group G] (K : Type) (V : Color K → Type)
    [∀ c, AddCommGroup (V c)] [∀ c, Module k (V c)] where
  /-- The representation at an index of the color `c`. -/
  rep : (c : Color K) → Representation k G (V c)
  /-- The invariant pairing `u ⊗ α ↦ u^μ α_μ` of the upper and lower spaces of the kind `κ`. -/
  pairing (κ : K) :
    ((rep ⟨κ, .up⟩).tprod (rep ⟨κ, .down⟩)).IntertwiningMap (Representation.trivial k G k)
  /-- The pairing is perfect. -/
  [isPerfPair : ∀ κ, (TensorProduct.curry (pairing κ).toLinearMap).IsPerfPair]
```

## B. The contraction of a color with its dual

> The contraction is built from the pairing. Its symmetry, invariance and perfectness follow from it.
> At the real Lorentz species, `S.contr .up u α` is `u^μ α_μ`, which is
> `Lorentz.Vector.contract (u ⊗ₜ α)`, and `S.contr .down α u` is the same number, `α_μ u^μ`.

**`Tensor.Species.contr`**, a def, [line 121](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L121).

> The contraction `u^μ α_μ` of `u : V c` with `α : V c.dual`, a bilinear map. It is the pairing
> at `⟨κ, up⟩`, and the pairing with its arguments swapped at `⟨κ, down⟩`.

```lean
noncomputable def contr : (c : Color K) → V c →ₗ[k] V c.dual →ₗ[k] k
```

**`Tensor.Species.contr_up`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L126).

> The contraction at an upper color is the pairing.

```lean
lemma contr_up (κ : K) (u : V ⟨κ, .up⟩) (α : V ⟨κ, .down⟩) :
    S.contr ⟨κ, .up⟩ u α = S.pairing κ (u ⊗ₜ α)
```

**`Tensor.Species.contr_down`**, a lemma, [line 130](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L130).

> The contraction at a lower color is the pairing with its arguments swapped.

```lean
lemma contr_down (κ : K) (α : V ⟨κ, .down⟩) (u : V ⟨κ, .up⟩) :
    S.contr ⟨κ, .down⟩ α u = S.pairing κ (u ⊗ₜ α)
```

**`Tensor.Species.contr_symm`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L134).

> The contraction is symmetric, `u^μ α_μ = α_μ u^μ`.

```lean
lemma contr_symm : ∀ (c : Color K) (u : V c) (α : V c.dual),
    S.contr c u α = S.contr c.dual α u
```

**`Tensor.Species.contr_isPerfPair`**, an instance, [line 140](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L140).

> The contraction of every color is a perfect pairing.

```lean
instance contr_isPerfPair : ∀ c, (S.contr c).IsPerfPair
```

**`Tensor.Species.contr_invariant`**, a lemma, [line 145](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L145).

> The contraction is invariant, `(Λu)^μ (Λα)_μ = u^μ α_μ` for every `Λ : G`.

```lean
lemma contr_invariant : ∀ (c : Color K) (g : G) (u : V c) (α : V c.dual),
    S.contr c (S.rep c g u) (S.rep c.dual g α) = S.contr c u α
```

**`Tensor.Species.contr_rep`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L153).

> Contracting `u` with `Λα` is contracting `Λ⁻¹u` with `α`.

```lean
lemma contr_rep (c : Color K) (g : G) (u : V c) (α : V c.dual) :
    S.contr c u (S.rep c.dual g α) = S.contr c (S.rep c g⁻¹ u) α
```

**`Tensor.Species.isReflexive`**, a lemma, [line 159](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L159).

> The vector space of a color is reflexive, by the perfect contraction with its dual.

```lean
lemma isReflexive (c : Color K) : Module.IsReflexive k (V c)
```

**`Tensor.Species.finite`**, a lemma, [line 164](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L164).

> The vector space of a color is finite-dimensional, as it is reflexive.

```lean
lemma finite (c : Color K) : Module.Finite k (V c)
```

## C. The dual space

> `S.toDual c` is `S.contr c` as an equivalence. It reads a vector as a linear form on the dual
> color. A Lorentz vector, for example, gives a linear form on covectors. `simp` rewrites
> `S.toDual c u α` to `S.contr c u α` (`toDual_apply`).

**`Tensor.Species.toDual`**, a def, [line 179](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L179).

> A vector of the color `c` as a linear form on `c.dual`, `u ↦ (α ↦ u^μ α_μ)`.

```lean
noncomputable def toDual (c : Color K) : (S.rep c).Equiv (S.rep c.dual).dual
```

**`Tensor.Species.toDual_apply`**, a lemma, [line 184](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L184).

> `S.toDual c u α` is the contraction `u^μ α_μ`.

```lean
lemma toDual_apply (c : Color K) (u : V c) (α : V c.dual) :
    @DFunLike.coe _ _ _ _ (@DFunLike.coe (no_index _) _ _ _ (S.toDual c) u) α =
      S.contr c u α
```

**`Tensor.Species.contr_toDual_symm_left`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L191).

> Contracting the vector of a linear form `f` on `c.dual` with `α` gives `f α`.

```lean
lemma contr_toDual_symm_left (c : Color K) (f : Module.Dual k (V c.dual)) (α : V c.dual) :
    S.contr c (no_index ((S.toDual c).symm f)) α = f α
```

**`Tensor.Species.contr_toDual_symm_right`**, a lemma, [line 198](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L198).

> Contracting `u` with the vector of a linear form `f` on `c` gives `f u`.

```lean
lemma contr_toDual_symm_right (c : Color K) (u : V c) (f : Module.Dual k (V c)) :
    S.contr c u (no_index ((S.toDual c.dual).symm f)) = f u
```

## D. Casts

> `S.cast p` moves a vector from `V a` to `V a'` along a proof `p : a = a'`, for colors equal only
> by a hypothesis, such as `c i = .up` for an index `i` of a tensor. Colors equal by computation, such
> as `c.dual.dual` and `c`, need no cast.

**`Tensor.Species.cast`**, an abbrev, [line 216](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L216).

> Moving a vector along `a = a'`, `Representation.Equiv.cast` of the representations.

```lean
protected noncomputable abbrev cast {a a' : Color K} (p : a = a') : (S.rep a).Equiv (S.rep a')
```

**`Tensor.Species.cast_cast`**, a lemma, [line 220](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean#L220).

> Moving a vector along `a = a'` and then `a' = a''` is moving it along `a = a''`.

```lean
protected lemma cast_cast {a a' a'' : Color K} (p : a = a') (p' : a' = a'') (v : V a) :
    S.cast p' (S.cast p v) = S.cast (p.trans p') v
```

## Depends on

- [Constructions on representations](../formathlib/part-02/representation.md)
- [Colors of tensor indices](color.md)

## Sources

- [Physlib/Mathematics/Tensors/Species.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/Mathematics/Tensors/Species.lean)
