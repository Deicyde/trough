---
declaration: module
origin: cited
lean: Tensor, Tensor.equiv, Tensor.instAddCommGroup, Tensor.addEquiv, Tensor.instModule, Tensor.linearEquiv, Tensor.linearEquiv_apply, Tensor.linearEquiv_symm_apply
statement: formalized
proof: formalized
---

# Tensors of a species

The module `Physlib.Mathematics.Tensors.Tensor`, [Physlib/Mathematics/Tensors/Tensor.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean): 22 declarations, 22 with a docstring.

> The tensors `Tensor S c` of a species `S` with colors `c : ι → Color K`, and the group action on
> them index by index.

## i. Overview

> `Tensor S c` is the vector space of tensors of a species `S` with one index for each `i : ι`, of
> color `c i`. It is built on Mathlib's tensor product `⨂[k] i, V (c i)` of the vector spaces of the
> colors, for any index type `ι` (A). The file defines
> - `Tensor S c`, a structure around `⨂[k] i, V (c i)`, with its vector space structure (A);
> - `Tensor.rep S c`, the action of `G` that transforms each index by the representation of its
>   color, and the action `Λ • T` (B);
> - `S.pure`, the pure tensors `⨂ₜ i, f i`, a multilinear map from Mathlib's
>   `PiTensorProduct.tprod`, with the action of `G` on them (C).
>
> For a real Lorentz tensor `T^μ_ν`, the index type has the two elements `μ` and `ν`, with
> `c μ = .up` and `c ν = .down`, and `Tensor S c` is the tensor product of `Lorentz.Vector d` and
> `Lorentz.CoVector d`. A vector `u` and a covector `α` give the pure tensor `u ⊗ α`, and
> `Λ • (u ⊗ α) = Λu ⊗ Λα`. The basis of tensors and the components `T^μ_ν` are in `Basis.lean`.

## ii. Key results

> - `Tensor` : the vector space of tensors, with `Tensor.linearEquiv` to `⨂[k] i, V (c i)`.
> - `Tensor.rep` : the group action on tensors.
> - `Species.pure` : a pure tensor, with `Tensor.ext_pure` : linear maps out of tensors that agree on
>   pure tensors are equal, and `Tensor.smul_pure` : the action on a pure tensor.

## iv. References

> None.

## A. Tensors

> A tensor holds only its element of `⨂[k] i, V (c i)`. The species is a parameter of the type,
> since all tensors of `S` share its representations and pairings, through which `G` acts (B).
> `Tensor S c` is a structure, so that its type records the species: tensors of two species on the
> same vector spaces have different types. A `def` would unfold to `⨂[k] i, V (c i)`, which does not
> mention `S`, and Lean would accept one as the other. `Tensor.linearEquiv S c` identifies
> `Tensor S c` with `⨂[k] i, V (c i)` for Mathlib's lemmas on the tensor product, and `ext`,
> `ofTensor_add`, `ofTensor_smul` and `toTensor_tprod` relate the two.

**`Tensor`**, a structure, [line 76](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L76).

> A tensor of a species with colors `c : ι → Color K`, a structure around an element of
> `⨂[k] i, V (c i)`.

```lean
structure Tensor (S : Tensor.Species k G K V) {ι : Type} (c : ι → Tensor.Color K) : Type where
  /-- The tensor of an element of `⨂[k] i, V (c i)`. -/
  toTensor (S) ::
  /-- The element of `⨂[k] i, V (c i)` of a tensor. -/
  ofTensor : ⨂[k] i, V (c i)
```

**`Tensor.equiv`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L88).

> Tensors as elements of `⨂[k] i, V (c i)`.

```lean
protected def equiv : Tensor S c ≃ ⨂[k] i, V (c i)
```

**`Tensor.instAddCommGroup`**, an instance, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L95).

> Tensors add as elements of `⨂[k] i, V (c i)`.

```lean
instance instAddCommGroup : AddCommGroup (Tensor S c)
```

**`Tensor.addEquiv`**, a def, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L99).

> Tensors as elements of `⨂[k] i, V (c i)`, an additive equivalence.

```lean
protected def addEquiv : Tensor S c ≃+ ⨂[k] i, V (c i)
```

**`Tensor.instModule`**, an instance, [line 104](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L104).

> Tensors are a vector space over `k`, as `⨂[k] i, V (c i)` is.

```lean
noncomputable instance instModule : Module k (Tensor S c)
```

**`Tensor.linearEquiv`**, a def, [line 108](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L108).

> Tensors as elements of `⨂[k] i, V (c i)`, a linear equivalence.

```lean
noncomputable def linearEquiv : Tensor S c ≃ₗ[k] ⨂[k] i, V (c i)
```

**`Tensor.linearEquiv_apply`**, a lemma, [line 114](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L114).

> `Tensor.linearEquiv S c t` is the element `t.ofTensor` of `⨂[k] i, V (c i)`.

```lean
lemma linearEquiv_apply (t : Tensor S c) : linearEquiv S c t = t.ofTensor
```

**`Tensor.linearEquiv_symm_apply`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L118).

> `(Tensor.linearEquiv S c).symm x` is the tensor `toTensor S x`.

```lean
lemma linearEquiv_symm_apply (x : ⨂[k] i, V (c i)) :
    (linearEquiv S c).symm x = toTensor S x
```

**`Tensor.ofTensor_add`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L123).

> Tensors add as their elements of `⨂[k] i, V (c i)`.

```lean
lemma ofTensor_add (t s : Tensor S c) : (t + s).ofTensor = t.ofTensor + s.ofTensor
```

**`Tensor.ofTensor_smul`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L127).

> Scalars multiply tensors as their elements of `⨂[k] i, V (c i)`.

```lean
lemma ofTensor_smul (r : k) (t : Tensor S c) : (r • t).ofTensor = r • t.ofTensor
```

**`Tensor.toTensor_ofTensor`**, a lemma, [line 131](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L131).

> A tensor is the tensor of its element of `⨂[k] i, V (c i)`.

```lean
lemma toTensor_ofTensor (t : Tensor S c) : toTensor S t.ofTensor = t
```

**`Tensor.instFinite`**, an instance, [line 134](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L134).

> Tensors on finitely many indices are finite-dimensional.

```lean
instance instFinite [Finite ι] : Module.Finite k (Tensor S c)
```

## B. The group action

> `Tensor.rep S c` transforms each index by the representation of its color. It is
> `Representation.piTprod` carried to tensors by `Tensor.linearEquiv` (`ofTensor_smul_eq_piTprod`).
> For a vector `u` and a covector `α`, `Λ • (u ⊗ α) = Λu ⊗ Λα` (`smul_pure`), in components
> `u^μ α_ν ↦ Λ^μ_ρ u^ρ (Λ⁻¹)^σ_ν α_σ`.

**`Tensor.rep`**, a def, [line 152](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L152).

> The action of the group on tensors, `Representation.piTprod` of the representations of the
> colors carried to tensors.

```lean
noncomputable def rep (c : ι → Color K) : Representation k G (Tensor S c)
```

**`Tensor.instDistribMulAction`**, an instance, [line 160](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L160).

> The action `Λ • T` of the group on tensors, `Tensor.rep S c Λ T`. For a group that Mathlib lets
> act on every complex vector space, such as `Circle`, `unitary ℂ` or `ℂˣ`, `z • T` is Mathlib's
> multiplication instead, so a species over such a group takes a one-field structure around the
> group.

```lean
noncomputable instance instDistribMulAction :
    DistribMulAction G (Tensor S c)
```

**`Tensor.ofTensor_smul_eq_piTprod`**, a lemma, [line 166](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L166).

> The element of `Λ • t` is `Representation.piTprod` applied to `t.ofTensor`.

```lean
lemma ofTensor_smul_eq_piTprod (g : G) (t : Tensor S c) :
    (g • t).ofTensor = Representation.piTprod (fun i => S.rep (c i)) g t.ofTensor
```

**`Tensor.instSMulCommClass`**, an instance, [line 173](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L173).

> The action of the group commutes with the scalars, `Λ • (r • T) = r • (Λ • T)`.

```lean
instance instSMulCommClass : SMulCommClass G k (Tensor S c)
```

## C. Pure tensors

> Every tensor is a sum of scalar multiples of pure tensors `S.pure f`, such as `u ⊗ α`. So linear
> maps out of tensors are equal if they agree on pure tensors (`ext_pure`), and `induction t` reduces
> to pure tensors (`inductionOn_pure`). `S.pure` is a multilinear map, so Mathlib's lemmas on
> multilinear maps apply to it. The group acts on a pure tensor vector by vector (`smul_pure`).

**`Tensor.Species.pure`**, a def, [line 190](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L190).

> The pure tensor `⨂ₜ i, f i` of vectors `f i` in `V (c i)`, such as `u ⊗ α`, as a multilinear
> map of the vectors.

```lean
noncomputable def Species.pure : (Π i, V (c i)) →ₘₗ[k] Tensor S c
```

**`Tensor.ofTensor_pure`**, a lemma, [line 195](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L195).

> A pure tensor is Mathlib's `⨂ₜ i, f i` in `⨂[k] i, V (c i)`.

```lean
lemma ofTensor_pure (f : Π i, V (c i)) : (S.pure f).ofTensor = ⨂ₜ[k] i, f i
```

**`Tensor.toTensor_tprod`**, a lemma, [line 199](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L199).

> The tensor of Mathlib's `⨂ₜ i, f i` is the pure tensor `S.pure f`.

```lean
lemma toTensor_tprod (f : Π i, V (c i)) : toTensor S (⨂ₜ[k] i, f i) = S.pure f
```

**`Tensor.inductionOn_pure`**, a lemma, [line 203](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L203).

> Induction on tensors through pure tensors, the default for `induction t`.

```lean
lemma inductionOn_pure {motive : Tensor S c → Prop} (t : Tensor S c)
    (pure : ∀ f : Π i, V (c i), motive (S.pure f))
    (smul : ∀ (r : k) t, motive t → motive (r • t))
    (add : ∀ t₁ t₂, motive t₁ → motive t₂ → motive (t₁ + t₂)) : motive t
```

**`Tensor.ext_pure`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L213).

> Two linear maps out of tensors are equal when they agree on pure tensors.

```lean
lemma ext_pure {E : Type*} [AddCommMonoid E] [Module k E] {f g : Tensor S c →ₗ[k] E}
    (h : ∀ p : Π i, V (c i), f (S.pure p) = g (S.pure p)) : f = g
```

**`Tensor.smul_pure`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean#L221).

> On a pure tensor the group acts on each vector by the representation of its color.

```lean
lemma smul_pure (g : G) (f : Π i, V (c i)) :
    g • S.pure f = S.pure fun i => S.rep (c i) g (f i)
```

## Depends on

- [Tensor species (Species)](species.md)

## Sources

- [Physlib/Mathematics/Tensors/Tensor.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/Tensors/Tensor.lean)
