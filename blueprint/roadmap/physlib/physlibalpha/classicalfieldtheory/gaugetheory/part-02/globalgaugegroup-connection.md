---
declaration: module
origin: cited
lean: GlobalGaugeGroup.GaugePotential, GlobalGaugeGroup.TrivialConnection, GlobalGaugeGroup.TrivialConnection.potential, GlobalGaugeGroup.TrivialConnection.potential_form, GlobalGaugeGroup.TrivialConnection.form_eq, GlobalGaugeGroup.GaugePotential.connection, GlobalGaugeGroup.GaugePotential.connection_form, GlobalGaugeGroup.GaugePotential.potential_connection
statement: formalized
proof: formalized
---

# Connections on the trivial gauge bundle

The module `PhyslibAlpha.ClassicalFieldTheory.GaugeTheory.GlobalGaugeGroup.Connection`, [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean): 22 declarations (4 instances with no name), 14 with a docstring.

> Smooth connection forms on the product bundle correspond to smooth gauge potentials on spacetime.

## i. Overview

> At `(x, g)` write a velocity as `(v, X)`, where its matrix velocity in the fiber is `g X`.
> A connection form returns `X` on vertical velocities and is equivariant under right translation.
> Restriction to the identity section gives the potential `A`. Equivariance and linearity then
> force the connection at every other point: `ω (x, g) (v, X) = Ad(g⁻¹) (A x v) + X`.
> Transporting the connection by `(x, g) ↦ (x, U x * g)` and restricting it to the identity
> section gives the potential `Ad(U) A - (dU) U⁻¹`.
>
> The group `G` is a closed subgroup of invertible matrices, and is not given manifold charts here.
> A connection is therefore called smooth when it is smooth along every smooth family of points
> and velocities, parametrized by a normed space; this is smoothness along plots, as in
> diffeology. The condition is neither too weak nor too strong: by
> `GlobalGaugeGroup.TrivialConnection.potentialEquiv` the smooth connections are exactly those
> whose potential is jointly smooth in point and velocity, the usual condition in physics.
>
> For a unitary gauge group, `A` is anti-Hermitian. The local formulation uses the Hermitian
> potential `a = −i A`. Multiplying the connection law by `−i` gives
> `a ↦ U a U⁻¹ + i (dU) U⁻¹`. Thus the additive shift is `i` times the right logarithmic
> derivative; the unscaled `(dU) U⁻¹` is the quantity modeled on jets by
> `GlobalGaugeGroup.maurerCartan`.

## ii. Key results

> - `GlobalGaugeGroup.TrivialConnection.potentialEquiv` : restriction to the identity section is
>   an equivalence between smooth connections and smooth gauge potentials.
> - `GlobalGaugeGroup.TrivialConnection.smul_form` : the gauge action on connections is the inverse
>   pullback under the gauge transformation.
> - `GlobalGaugeGroup.TrivialConnection.potential_smul` : restriction to the identity section
>   intertwines the gauge actions on connections and potentials.
> - `GlobalGaugeGroup.GaugePotential.smul_form` : the resulting transformation law on potentials.
> - `GlobalGaugeGroup.GaugePotential.neg_I_smul_smul_form` : the same law for the physics
>   potential `a = −i A`, with shift `+i (dU) U⁻¹`.
> - `GlobalGaugeGroup.GaugePotential.isHermitian_neg_I_smul_form` : for a unitary gauge group the
>   physics potential is Hermitian.

## iv. References

> * D. Bleecker, *Gauge Theory and Variational Principles*, Addison-Wesley, 1981,
>   Chapter 2, §2.2; Chapter 3, §3.2. [ref: bleecker\_1981]

## A. Smooth potentials and connection forms

**`GlobalGaugeGroup.GaugePotential`**, a structure, [line 77](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L77).

> A Lie-algebra-valued spacetime one-form whose evaluation is smooth in point and velocity.

```lean
structure GaugePotential where
  /-- The linear map at each spacetime point. -/
  form : SpaceTime d → SpaceTime d →ₗ[ℝ] G.lieAlgebra
  /-- The matrix `A x v` depends smoothly on the point `x` and the velocity `v` together. -/
  smooth : ContDiff ℝ ∞ fun z : SpaceTime d × SpaceTime d => (form z.1 z.2 : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.TrivialConnection`**, a structure, [line 85](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L85).

> A smooth principal connection form in left-translated fiber velocity coordinates: at
> `(x, g)` a velocity is written `(v, X)`, with matrix velocity `g X` in the fiber.

```lean
structure TrivialConnection where
  /-- The connection evaluated on spacetime and fiber velocities. -/
  form : TotalSpace G.toSubgroup (G.TrivialBundle d) →
    (SpaceTime d × G.lieAlgebra) →ₗ[ℝ] G.lieAlgebra
  /-- On a vertical velocity `(0, X)` the connection returns the generator `X`. -/
  vertical : ∀ z X, form z (0, X) = X
  /-- Right translation by `h` acts on the values of the connection by `Ad(h⁻¹)`. -/
  equivariant : ∀ z (h : G.toSubgroup) v X, form (z <• h) (v, G.adjoint h⁻¹ X) =
    G.adjoint h⁻¹ (form z (v, X))
  /-- The connection is smooth along every smooth family of points and velocities. Since `G`
    has no manifold charts here, smoothness is tested along such families (plots). Parameter
    spaces in `Type` are enough: those used here are spacetime and its products. -/
  smooth : ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (x v : E → SpaceTime d) (g : E → G.toSubgroup) (X : E → G.lieAlgebra),
    ContDiff ℝ ∞ x → ContDiff ℝ ∞ v → ContDiff ℝ ∞ (fun e => ((g e).1 : Matrix κ κ ℂ)) →
    ContDiff ℝ ∞ (fun e => (X e : Matrix κ κ ℂ)) →
    ContDiff ℝ ∞ fun e => (form ⟨x e, g e⟩ (v e, X e) : Matrix κ κ ℂ)
```

## B. Restriction and reconstruction

**`GlobalGaugeGroup.TrivialConnection.potential`**, a def, [line 110](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L110).

> Pull a connection back along the identity section `x ↦ (x, 1)`.

```lean
noncomputable def TrivialConnection.potential (c : G.TrivialConnection d) : G.GaugePotential d
```

**`GlobalGaugeGroup.TrivialConnection.potential_form`**, a lemma, [line 116](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L116).

```lean
lemma TrivialConnection.potential_form (c : G.TrivialConnection d) (x v : SpaceTime d) :
    c.potential.form x v = c.form ⟨x, 1⟩ (v, 0)
```

**`GlobalGaugeGroup.TrivialConnection.form_eq`**, a lemma, [line 120](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L120).

> Equivariance fixes the spacetime component; vertical reproduction fixes the rest.

```lean
lemma TrivialConnection.form_eq (c : G.TrivialConnection d) (x : SpaceTime d)
    (g : G.toSubgroup) (v : SpaceTime d) (X : G.lieAlgebra) :
    c.form ⟨x, g⟩ (v, X) = G.adjoint g⁻¹ (c.potential.form x v) + X
```

**`GlobalGaugeGroup.GaugePotential.connection`**, a def, [line 129](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L129).

> Extend a spacetime potential to the bundle by equivariance and vertical reproduction.

```lean
noncomputable def GaugePotential.connection (A : G.GaugePotential d) : G.TrivialConnection d
```

**`GlobalGaugeGroup.GaugePotential.connection_form`**, a lemma, [line 141](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L141).

```lean
lemma GaugePotential.connection_form (A : G.GaugePotential d) (x : SpaceTime d)
    (g : G.toSubgroup) (v : SpaceTime d) (X : G.lieAlgebra) :
    A.connection.form ⟨x, g⟩ (v, X) = G.adjoint g⁻¹ (A.form x v) + X
```

**`GlobalGaugeGroup.GaugePotential.potential_connection`**, a lemma, [line 147](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L147).

> Restricting the reconstructed connection to the identity section returns the potential.

```lean
lemma GaugePotential.potential_connection (A : G.GaugePotential d) :
    A.connection.potential = A
```

**`GlobalGaugeGroup.TrivialConnection.connection_potential`**, a lemma, [line 154](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L154).

> A connection is reconstructed from its restriction to the identity section.

```lean
lemma TrivialConnection.connection_potential (c : G.TrivialConnection d) :
    c.potential.connection = c
```

**`GlobalGaugeGroup.TrivialConnection.potentialEquiv`**, a def, [line 160](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L160).

> Smooth connections on the trivial bundle correspond to smooth spacetime potentials.

```lean
noncomputable def TrivialConnection.potentialEquiv :
    G.TrivialConnection d ≃ G.GaugePotential d
```

**`GlobalGaugeGroup.TrivialConnection.potentialEquiv_apply`**, a lemma, [line 168](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L168).

```lean
lemma TrivialConnection.potentialEquiv_apply (c : G.TrivialConnection d) :
    TrivialConnection.potentialEquiv c = c.potential
```

**`GlobalGaugeGroup.TrivialConnection.potentialEquiv_symm_apply`**, a lemma, [line 172](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L172).

```lean
lemma TrivialConnection.potentialEquiv_symm_apply (A : G.GaugePotential d) :
    TrivialConnection.potentialEquiv.symm A = A.connection
```

## C. Gauge transformations

**An instance with no name**, [line 185](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L185).

> Pull a connection form back by the inverse of `(x, g) ↦ (x, U x * g)`. Differentiating
> `U x * g` shows that this map sends the velocity `(v, X)` to
> `(v, X + Ad((U x * g)⁻¹) (R(U)(v)))`; at each bundle point the transformed form undoes this
> shift and evaluates the original connection at the preimage.

```lean
noncomputable instance : SMul (G.smoothLocalGaugeTransforms d) (G.TrivialConnection d)
```

**`GlobalGaugeGroup.TrivialConnection.smul_form_apply`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L205).

```lean
lemma TrivialConnection.smul_form_apply (U : G.smoothLocalGaugeTransforms d)
    (c : G.TrivialConnection d) (x : SpaceTime d) (g : G.toSubgroup)
    (v : SpaceTime d) (X : G.lieAlgebra) :
    (U • c).form ⟨x, g⟩ (v, X) =
      c.form ⟨x, (U.1 x)⁻¹ * g⟩ (v, X - G.adjoint g⁻¹ (R[U] x v))
```

**`GlobalGaugeGroup.TrivialConnection.smul_form`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L213).

> Evaluating the transformed connection on the image velocity recovers the original form.
> This characterizes inverse pullback on the whole bundle, not only on the identity section.

```lean
lemma TrivialConnection.smul_form (U : G.smoothLocalGaugeTransforms d)
    (c : G.TrivialConnection d) (z : TotalSpace G.toSubgroup (G.TrivialBundle d))
    (v : SpaceTime d) (X : G.lieAlgebra) :
    (U • c).form (GaugeTransform.ofContinuousMap U.1 z)
      (v, X + G.adjoint (U.1 z.proj * z.snd)⁻¹ (R[U] z.proj v)) = c.form z (v, X)
```

**An instance with no name**, [line 221](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L221).

```lean
noncomputable instance : SMul (G.smoothLocalGaugeTransforms d) (G.GaugePotential d)
```

**`GlobalGaugeGroup.TrivialConnection.potential_smul`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L226).

> Restriction to the identity section is equivariant with respect to the gauge action.

```lean
lemma TrivialConnection.potential_smul (U : G.smoothLocalGaugeTransforms d)
    (c : G.TrivialConnection d) :
    (U • c).potential = U • c.potential
```

**`GlobalGaugeGroup.GaugePotential.smul_form`**, a lemma, [line 232](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L232).

> In the canonical section a smooth gauge transformation acts by `Ad(U) A - (dU) U⁻¹`.

```lean
lemma GaugePotential.smul_form (U : G.smoothLocalGaugeTransforms d) (A : G.GaugePotential d)
    (x v : SpaceTime d) :
    (U • A).form x v = G.adjoint (U.1 x) (A.form x v) - R[U] x v
```

**`GlobalGaugeGroup.GaugePotential.neg_I_smul_smul_form`**, a lemma, [line 243](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L243).

> In the physics convention `a = −i A`, the additive shift is `+i (dU) U⁻¹`. The identity
> holds in the ambient matrices; `a` is Hermitian when the gauge group is unitary
> (`GaugePotential.isHermitian_neg_I_smul_form`).

```lean
lemma GaugePotential.neg_I_smul_smul_form (U : G.smoothLocalGaugeTransforms d)
    (A : G.GaugePotential d) (x v : SpaceTime d) :
    (-Complex.I) • ((U • A).form x v : Matrix κ κ ℂ) =
      ((U.1 x).1 : Matrix κ κ ℂ) * ((-Complex.I) • (A.form x v : Matrix κ κ ℂ)) *
        (↑(U.1 x).1⁻¹ : Matrix κ κ ℂ) + Complex.I • (R[U] x v : Matrix κ κ ℂ)
```

**`GlobalGaugeGroup.GaugePotential.isHermitian_neg_I_smul_form`**, a lemma, [line 253](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L253).

> For a unitary gauge group the physics potential `a = −i A` is Hermitian, since `A` takes
> values in the anti-Hermitian generators.

```lean
lemma GaugePotential.isHermitian_neg_I_smul_form
    (hG : ∀ g ∈ G.toSubgroup, star (g : Matrix κ κ ℂ) * g = 1) (A : G.GaugePotential d)
    (x v : SpaceTime d) : ((-Complex.I) • (A.form x v : Matrix κ κ ℂ)).IsHermitian
```

**An instance with no name**, [line 260](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L260).

```lean
noncomputable instance : MulAction (G.smoothLocalGaugeTransforms d) (G.GaugePotential d)
```

**An instance with no name**, [line 270](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean#L270).

```lean
noncomputable instance : MulAction (G.smoothLocalGaugeTransforms d) (G.TrivialConnection d)
```

## Depends on

- [Gauge transformations of principal bundles](globalgaugegroup-gaugetransformation.md)

## Sources

- [PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GlobalGaugeGroup/Connection.lean)
