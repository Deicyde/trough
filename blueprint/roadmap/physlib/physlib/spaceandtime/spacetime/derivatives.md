---
declaration: module
origin: cited
lean: SpaceTime.deriv, SpaceTime.deriv_eq, SpaceTime.derivOfManifold, SpaceTime.derivOfManifold_eq, SpaceTime.deriv_eq_mfderiv, SpaceTime.deriv_eq_derivOfManifold, SpaceTime.derivOfManifold_const, SpaceTime.differentiable_vector
statement: formalized
proof: formalized
---

# Derivatives on SpaceTime

The module `Physlib.SpaceAndTime.SpaceTime.Derivatives`, [Physlib/SpaceAndTime/SpaceTime/Derivatives.lean](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean): 51 declarations, 25 with a docstring.

## i. Overview

> In this module we define and prove basic lemmas about derivatives of functions and
> distributions on `SpaceTime d`.

## ii. Key results

> - `deriv` : The derivative of a function `SpaceTime d → M` along the `μ` coordinate.
> - `derivOfManifold` : The derivative of a function from `SpaceTime d` to a manifold along
>   the `μ` coordinate.
> - `contDiff_deriv` : If `f` is `C^{n+1}` then `∂_ μ f` is `C^n`.
> - `differentiable_deriv` : If `f` is `C^2` then `∂_ μ f` is differentiable.
> - `deriv_commute` : Derivatives on `SpaceTime d` commute (Clairaut's theorem).
> - `deriv_sum_inr` : The derivative along a spatial coordinate in terms of the
>   derivative on `Space d`.
> - `deriv_sum_inl` : The derivative along the temporal coordinate in terms of the
>   derivative on `Time`.
> - `iteratedDeriv` : Iterated derivatives along a multiset of coordinates.
> - `iteratedDeriv_mul` : The all-orders Leibniz rule for iterated derivatives.
> - `derivOfTempDist` : The derivative of a tempered distribution on `SpaceTime d` along the
>   `μ` coordinate.
> - `derivOfTempDist_commute` : Derivatives of tempered distributions on `SpaceTime d` commute.

## iv. References

> * None.

## A. Derivatives of functions on `SpaceTime d`

### A.1. The definition of the derivative

**`SpaceTime.deriv`**, a def, [line 88](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L88).

> The derivative of a function `SpaceTime d → ℝ` along the `μ` coordinate.

```lean
noncomputable def deriv {M : Type} [AddCommGroup M] [Module ℝ M] [TopologicalSpace M]
    {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) : SpaceTime d → M
```

**`SpaceTime.deriv_eq`**, a lemma, [line 95](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L95).

```lean
lemma deriv_eq {M : Type} [AddCommGroup M] [Module ℝ M] [TopologicalSpace M]
    {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) (y : SpaceTime d) :
    ∂_ μ f y =
    fderiv ℝ f y (Lorentz.Vector.basis μ)
```

**`SpaceTime.derivOfManifold`**, a def, [line 103](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L103).

> The derivative of a function from `SpaceTime d` to a manifold along the `μ`
> coordinate, as a tangent vector at the value of the function.

```lean
noncomputable def derivOfManifold {E H N : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [TopologicalSpace H] (I : ModelWithCorners ℝ E H) [TopologicalSpace N]
    [ChartedSpace H N] {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → N) :
    (y : SpaceTime d) → TangentSpace I (f y)
```

**`SpaceTime.derivOfManifold_eq`**, a lemma, [line 110](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L110).

```lean
lemma derivOfManifold_eq {E H N : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [TopologicalSpace H] (I : ModelWithCorners ℝ E H) [TopologicalSpace N]
    [ChartedSpace H N] {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → N)
    (y : SpaceTime d) :
    derivOfManifold I μ f y =
      mfderiv 𝓘(ℝ, SpaceTime d) I f y
        ((Lorentz.Vector.basis μ : SpaceTime d) : TangentSpace 𝓘(ℝ, SpaceTime d) y)
```

**`SpaceTime.deriv_eq_mfderiv`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L119).

> The spacetime derivative is the manifold derivative for functions into normed spaces.

```lean
lemma deriv_eq_mfderiv {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) (y : SpaceTime d) :
    deriv μ f y =
      mfderiv 𝓘(ℝ, SpaceTime d) 𝓘(ℝ, M) f y
        ((Lorentz.Vector.basis μ : SpaceTime d) : TangentSpace 𝓘(ℝ, SpaceTime d) y)
```

**`SpaceTime.deriv_eq_derivOfManifold`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L127).

```lean
lemma deriv_eq_derivOfManifold {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) (y : SpaceTime d) :
    deriv μ f y = derivOfManifold 𝓘(ℝ, M) μ f y
```

**`SpaceTime.derivOfManifold_const`**, a lemma, [line 134](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L134).

```lean
lemma derivOfManifold_const {E H N : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [TopologicalSpace H] (I : ModelWithCorners ℝ E H) [TopologicalSpace N]
    [ChartedSpace H N] {d : ℕ} (μ : Fin 1 ⊕ Fin d) (n : N) (y : SpaceTime d) :
    derivOfManifold I μ (fun _ : SpaceTime d => n) y = 0
```

### A.2. Basic equality lemmas

**`SpaceTime.differentiable_vector`**, a lemma, [line 148](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L148).

```lean
lemma differentiable_vector {d : ℕ} (f : SpaceTime d → Lorentz.Vector d) :
    (∀ ν, Differentiable ℝ (fun x => f x ν)) ↔ Differentiable ℝ f
```

**`SpaceTime.contDiff_vector`**, a lemma, [line 155](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L155).

```lean
lemma contDiff_vector {d : ℕ} (f : SpaceTime d → Lorentz.Vector d) :
    (∀ ν, ContDiff ℝ n (fun x => f x ν)) ↔ ContDiff ℝ n f
```

**`SpaceTime.fderiv_vector`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L162).

```lean
lemma fderiv_vector {d : ℕ} (f : SpaceTime d → Lorentz.Vector d)
    (hf : Differentiable ℝ f) (y dt : SpaceTime d) (ν : Fin 1 ⊕ Fin d) :
    fderiv ℝ f y dt ν = fderiv ℝ (fun x => f x ν) y dt
```

**`SpaceTime.deriv_apply_eq`**, a lemma, [line 170](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L170).

```lean
lemma deriv_apply_eq {d : ℕ} (μ ν : Fin 1 ⊕ Fin d) (f : SpaceTime d → Lorentz.Vector d)
    (hf : Differentiable ℝ f)
    (y : SpaceTime d) :
    ∂_ μ f y ν = fderiv ℝ (fun x => f x ν) y (Lorentz.Vector.basis μ)
```

**`SpaceTime.deriv_coord`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L177).

```lean
lemma deriv_coord {d : ℕ} (μ ν : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun x => x ν) = if μ = ν then 1 else 0
```

### A.3. Linearity of the derivative

**`SpaceTime.deriv_const`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L194).

> The derivative of a constant function on spacetime vanishes.

```lean
lemma deriv_const {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (μ : Fin 1 ⊕ Fin d) (m : M) :
    ∂_ μ (fun _ => m) = 0
```

**`SpaceTime.deriv_zero`**, a lemma, [line 200](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L200).

```lean
lemma deriv_zero {d : ℕ} (μ : Fin 1 ⊕ Fin d) : SpaceTime.deriv μ (fun _ => (0 : ℝ)) = 0
```

**`SpaceTime.deriv_add`**, a lemma, [line 205](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L205).

> Derivatives on spacetime distribute over addition.

```lean
lemma deriv_add {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (μ : Fin 1 ⊕ Fin d) (f g : SpaceTime d → M) (hf : Differentiable ℝ f)
    (hg : Differentiable ℝ g) :
    ∂_ μ (f + g) = ∂_ μ f + ∂_ μ g
```

**`SpaceTime.deriv_const_smul`**, a lemma, [line 213](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L213).

> Derivatives on spacetime commute with multiplication by a constant.

```lean
lemma deriv_const_smul {M R : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] [Semiring R]
    [Module R M] [SMulCommClass ℝ R M] [ContinuousConstSMul R M] {d : ℕ}
    (μ : Fin 1 ⊕ Fin d) (c : R) {f : SpaceTime d → M} (hf : Differentiable ℝ f) :
    ∂_ μ (c • f) = c • ∂_ μ f
```

**`SpaceTime.deriv_clm_comp`**, a lemma, [line 221](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L221).

> Derivatives on spacetime commute with continuous linear maps.

```lean
lemma deriv_clm_comp {M N : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    [NormedAddCommGroup N] [NormedSpace ℝ N] {d : ℕ} (μ : Fin 1 ⊕ Fin d) (L : M →L[ℝ] N)
    {f : SpaceTime d → M} (hf : Differentiable ℝ f) :
    ∂_ μ (L ∘ f) = L ∘ ∂_ μ f
```

### A.4. Smoothness and differentiability of the derivative

**`SpaceTime.contDiff_deriv`**, a lemma, [line 239](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L239).

> If `f` is `C^{n+1}` then `∂_ μ f` is `C^n`.

```lean
lemma contDiff_deriv {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    {n : WithTop ℕ∞} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) (hf : ContDiff ℝ (n + 1) f) :
    ContDiff ℝ n (∂_ μ f)
```

**`SpaceTime.differentiable_deriv`**, a lemma, [line 248](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L248).

> If `f` is `C^2` then `∂_ μ f` is differentiable.

```lean
lemma differentiable_deriv {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) (hf : ContDiff ℝ 2 f) :
    Differentiable ℝ (∂_ μ f)
```

### A.5. Derivatives commute

**`SpaceTime.deriv_commute`**, a lemma, [line 260](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L260).

> Derivatives on spacetime commute with one another (Clairaut's theorem).

```lean
lemma deriv_commute {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (μ ν : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) (hf : ContDiff ℝ 2 f) :
    ∂_ μ (∂_ ν f) = ∂_ ν (∂_ μ f)
```

**`SpaceTime.foldl_deriv_perm`**, a lemma, [line 277](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L277).

> For a smooth function, iterated derivatives along a list of directions do not depend on the
> order of the list.

```lean
lemma foldl_deriv_perm {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    {l₁ l₂ : List (Fin 1 ⊕ Fin d)} (h : l₁.Perm l₂) {f : SpaceTime d → M}
    (hf : ContDiff ℝ ∞ f) :
    l₁.foldl (fun g μ => ∂_ μ g) f = l₂.foldl (fun g μ => ∂_ μ g) f
```

### A.6. The derivative of a function composed with a Lorentz transformation

**`SpaceTime.deriv_comp_lorentz_action`**, a lemma, [line 295](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L295).

```lean
lemma deriv_comp_lorentz_action {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (μ : Fin 1 ⊕ Fin d)
    (f : SpaceTime d → M) (hf : Differentiable ℝ f) (Λ : LorentzGroup d)
    (x : SpaceTime d) :
    ∂_ μ (fun x => f (Λ • x)) x = ∑ ν, Λ.1 ν μ • ∂_ ν f (Λ • x)
```

**`SpaceTime.deriv_equivariant`**, a lemma, [line 313](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L313).

```lean
lemma deriv_equivariant (f : SpaceTime d → M) (Λ : LorentzGroup d) (x : SpaceTime d)
    (hf : Differentiable ℝ f) (μ : Fin 1 ⊕ Fin d) :
    ∂_ μ (fun x => Λ • f (Λ⁻¹ • x)) x =
    ∑ ν, Λ⁻¹.1 ν μ • Λ • ∂_ ν f (Λ⁻¹ • x)
```

### A.7. Spacetime derivatives in terms of time and space derivatives

**`SpaceTime.deriv_sum_inr`**, a lemma, [line 336](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L336).

```lean
lemma deriv_sum_inr {d : ℕ} {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (c : SpeedOfLight) (f : SpaceTime d → M)
    (hf : Differentiable ℝ f) (x : SpaceTime d) (i : Fin d) :
    ∂_ (Sum.inr i) f x
    = Space.deriv i (fun y => f ((toTimeAndSpace c).symm ((toTimeAndSpace c x).1, y)))
      (toTimeAndSpace c x).2
```

**`SpaceTime.deriv_sum_inl`**, a lemma, [line 361](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L361).

```lean
lemma deriv_sum_inl {d : ℕ} {M : Type} [NormedAddCommGroup M]
    [NormedSpace ℝ M] (c : SpeedOfLight) (f : SpaceTime d → M)
    (hf : Differentiable ℝ f) (x : SpaceTime d) :
    ∂_ (Sum.inl 0) f x
    = (1/(c : ℝ)) • Time.deriv (fun t => f ((toTimeAndSpace c).symm (t, (toTimeAndSpace c x).2)))
      (toTimeAndSpace c x).1
```

### A.8. Iterated derivatives

> Derivatives along different directions commute for smooth functions, so an iterated derivative of
> a smooth function depends only on how many times each direction occurs. We therefore index iterated
> derivatives by a multiset `s` of directions and write `iteratedDeriv s f`. For an arbitrary function
> the derivatives are taken in the order of the list `s.toList`, and the lemmas that reorder
> directions assume that `f` is smooth.

**`SpaceTime.iteratedDeriv`**, a def, [line 404](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L404).

> The iterated derivative of `f`, differentiating once along each element of `s`.

```lean
noncomputable def iteratedDeriv {M : Type} [AddCommGroup M] [Module ℝ M] [TopologicalSpace M]
    {d : ℕ} (s : Multiset (Fin 1 ⊕ Fin d)) (f : SpaceTime d → M) : SpaceTime d → M
```

**`SpaceTime.iteratedDeriv_zero`**, a lemma, [line 409](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L409).

```lean
lemma iteratedDeriv_zero {M : Type} [AddCommGroup M] [Module ℝ M] [TopologicalSpace M] {d : ℕ}
    (f : SpaceTime d → M) :
    iteratedDeriv 0 f = f
```

**`SpaceTime.iteratedDeriv_singleton`**, a lemma, [line 415](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L415).

```lean
lemma iteratedDeriv_singleton {M : Type} [AddCommGroup M] [Module ℝ M] [TopologicalSpace M]
    {d : ℕ} (μ : Fin 1 ⊕ Fin d) (f : SpaceTime d → M) :
    iteratedDeriv {μ} f = ∂_ μ f
```

**`SpaceTime.contDiff_iteratedDeriv`**, a lemma, [line 421](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L421).

> Iterated derivatives of a smooth function are smooth.

```lean
lemma contDiff_iteratedDeriv {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (s : Multiset (Fin 1 ⊕ Fin d)) {f : SpaceTime d → M} (hf : ContDiff ℝ ∞ f) :
    ContDiff ℝ ∞ (iteratedDeriv s f)
```

**`SpaceTime.iteratedDeriv_cons`**, a lemma, [line 430](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L430).

> An iterated derivative of a smooth function may begin with any of its directions.

```lean
lemma iteratedDeriv_cons {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (μ : Fin 1 ⊕ Fin d) (s : Multiset (Fin 1 ⊕ Fin d)) {f : SpaceTime d → M}
    (hf : ContDiff ℝ ∞ f) :
    iteratedDeriv (μ ::ₘ s) f = iteratedDeriv s (∂_ μ f)
```

**`SpaceTime.iteratedDeriv_add`**, a lemma, [line 439](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L439).

> Iterated derivatives of smooth functions distribute over addition.

```lean
lemma iteratedDeriv_add {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    (s : Multiset (Fin 1 ⊕ Fin d)) {f g : SpaceTime d → M} (hf : ContDiff ℝ ∞ f)
    (hg : ContDiff ℝ ∞ g) :
    iteratedDeriv s (f + g) = iteratedDeriv s f + iteratedDeriv s g
```

**`SpaceTime.iteratedDeriv_const_smul`**, a lemma, [line 452](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L452).

> Iterated derivatives of smooth functions commute with multiplication by a constant.

```lean
lemma iteratedDeriv_const_smul {M R : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] [Semiring R]
    [Module R M] [SMulCommClass ℝ R M] [ContinuousConstSMul R M] {d : ℕ}
    (s : Multiset (Fin 1 ⊕ Fin d)) (c : R) {f : SpaceTime d → M} (hf : ContDiff ℝ ∞ f) :
    iteratedDeriv s (c • f) = c • iteratedDeriv s f
```

**`SpaceTime.iteratedDeriv_clm_comp`**, a lemma, [line 465](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L465).

> Iterated derivatives of smooth functions commute with continuous linear maps.

```lean
lemma iteratedDeriv_clm_comp {M N : Type} [NormedAddCommGroup M] [NormedSpace ℝ M]
    [NormedAddCommGroup N] [NormedSpace ℝ N] {d : ℕ} (s : Multiset (Fin 1 ⊕ Fin d))
    (L : M →L[ℝ] N) {f : SpaceTime d → M} (hf : ContDiff ℝ ∞ f) :
    iteratedDeriv s (L ∘ f) = L ∘ iteratedDeriv s f
```

### A.9. The product rule

> For functions valued in a normed algebra, `∂_μ (f g) = (∂_μ f) g + f (∂_μ g)`, keeping the order
> of the factors. Iterating, each direction in `s` acts on either `f` or `g`, so `∂^s (f g)` is the
> sum of `(∂^t₁ f) (∂^t₂ g)` over the splits `t₁ + t₂ = s` in `Multiset.antidiagonal s`, the analogue
> of `SpaceTimeAlgebra.iteratedPDeriv_mul` for smooth functions.

**`SpaceTime.deriv_mul`**, a lemma, [line 489](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L489).

> The product rule for derivatives on spacetime.

```lean
lemma deriv_mul {𝔸 : Type} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] {d : ℕ} (μ : Fin 1 ⊕ Fin d)
    {f g : SpaceTime d → 𝔸} (hf : Differentiable ℝ f) (hg : Differentiable ℝ g) :
    ∂_ μ (f * g) = ∂_ μ f * g + f * ∂_ μ g
```

**`SpaceTime.iteratedDeriv_mul`**, a lemma, [line 497](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L497).

> The all-orders Leibniz rule for iterated derivatives of smooth functions on spacetime.

```lean
lemma iteratedDeriv_mul {𝔸 : Type} [NormedRing 𝔸] [NormedAlgebra ℝ 𝔸] {d : ℕ}
    (s : Multiset (Fin 1 ⊕ Fin d)) {f g : SpaceTime d → 𝔸} (hf : ContDiff ℝ ∞ f)
    (hg : ContDiff ℝ ∞ g) :
    iteratedDeriv s (f * g) =
      (s.antidiagonal.map fun p => iteratedDeriv p.1 f * iteratedDeriv p.2 g).sum
```

### A.10. Derivatives of maps into closed subspaces

> If `f` takes values in a closed real subspace, so do its difference quotients and their limits.
> At points where `f` is not differentiable, its Fréchet derivative is zero, also in the subspace.

**`SpaceTime.deriv_mem_of_isClosed`**, a lemma, [line 530](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L530).

> Each spacetime derivative of a map valued in a closed real subspace remains in that subspace.

```lean
lemma deriv_mem_of_isClosed {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    {S : Submodule ℝ M} (hS : IsClosed (S : Set M)) (μ : Fin 1 ⊕ Fin d)
    {f : SpaceTime d → M} (hmem : ∀ x, f x ∈ S) (x : SpaceTime d) :
    ∂_ μ f x ∈ S
```

**`SpaceTime.iteratedDeriv_mem_of_isClosed`**, a lemma, [line 542](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L542).

> All iterated derivatives of a map valued in a closed real subspace remain in that
> subspace.

```lean
lemma iteratedDeriv_mem_of_isClosed {M : Type} [NormedAddCommGroup M] [NormedSpace ℝ M] {d : ℕ}
    {S : Submodule ℝ M} (hS : IsClosed (S : Set M)) (s : Multiset (Fin 1 ⊕ Fin d))
    {f : SpaceTime d → M} (hmem : ∀ x, f x ∈ S) (x : SpaceTime d) :
    iteratedDeriv s f x ∈ S
```

## B. Derivatives of distributions

**`SpaceTime.derivOfTempDist`**, a def, [line 561](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L561).

> Given a tempered distribution (function) `f : SpaceTime d →d[ℝ] M` the derivative
> of `f` in direction `μ`.

```lean
noncomputable def derivOfTempDist {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (μ : Fin 1 ⊕ Fin d) : ((SpaceTime d) →d[ℝ] M) →ₗ[ℝ] (SpaceTime d) →d[ℝ] M
```

**`SpaceTime.derivOfTempDist_apply`**, a lemma, [line 576](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L576).

```lean
lemma derivOfTempDist_apply {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (μ : Fin 1 ⊕ Fin d) (f : (SpaceTime d) →d[ℝ] M) (ε : 𝓢(SpaceTime d, ℝ)) :
    derivOfTempDist μ f ε = fderivD ℝ f ε (Lorentz.Vector.basis μ)
```

**`SpaceTime.derivOfTempDist_apply'`**, a lemma, [line 581](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L581).

```lean
lemma derivOfTempDist_apply' {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (μ : Fin 1 ⊕ Fin d) (f : (SpaceTime d) →d[ℝ] M) (ε : 𝓢(SpaceTime d, ℝ)) :
    derivOfTempDist μ f ε =
    - f ((SchwartzMap.evalCLM ℝ (SpaceTime d) ℝ (Lorentz.Vector.basis μ))
    ((fderivCLM ℝ (SpaceTime d) ℝ) ε))
```

**`SpaceTime.apply_fderiv_eq_derivOfTempDist`**, a lemma, [line 588](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L588).

```lean
lemma apply_fderiv_eq_derivOfTempDist {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (μ : Fin 1 ⊕ Fin d) (f : (SpaceTime d) →d[ℝ] M) (ε : 𝓢(SpaceTime d, ℝ)) :
    f ((SchwartzMap.evalCLM ℝ (SpaceTime d) ℝ (Lorentz.Vector.basis μ))
    ((fderivCLM ℝ (SpaceTime d) ℝ) ε)) =
    - derivOfTempDist μ f ε
```

### B.1. Commutation of derivatives of distributions

**`SpaceTime.derivOfTempDist_commute`**, a lemma, [line 602](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L602).

```lean
lemma derivOfTempDist_commute {M d} [NormedAddCommGroup M] [NormedSpace ℝ M]
    (μ ν : Fin 1 ⊕ Fin d) (f : (SpaceTime d) →d[ℝ] M) :
    derivOfTempDist μ (derivOfTempDist ν f) = derivOfTempDist ν (derivOfTempDist μ f)
```

### B.2. Lorentz group action on derivatives of distributions

> We now show how the Lorentz group action on distributions interacts with derivatives.

**`SpaceTime.derivOfTempDist_comp_lorentz_action`**, a lemma, [line 619](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L619).

```lean
lemma derivOfTempDist_comp_lorentz_action {μ : Fin 1 ⊕ Fin d} (Λ : LorentzGroup d)
    (f : (SpaceTime d) →d[ℝ] M) :
    derivOfTempDist μ (Λ • f) = ∑ ν, Λ⁻¹.1 ν μ • (Λ • derivOfTempDist ν f)
```

## C. Derivatives of tensors

> Given a function `f : SpaceTime d → M` where `M` is a tensor space, we can define the
> derivative of `f` as a tensor. In particular this is `∂_μ f` viewed as a tensor in
> `Lorentz.CoVector d ⊗[ℝ] M`.

**`SpaceTime.derivOfTensor`**, a def, [line 672](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L672).

> The derivative of a tensor, as a tensor.

```lean
def derivOfTensor (f : SpaceTime d → M) :
    SpaceTime d → Lorentz.CoVector d ⊗[ℝ] M
```

**`SpaceTime.derivOfTensor_equivariant`**, a lemma, [line 676](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L676).

```lean
lemma derivOfTensor_equivariant (f : SpaceTime d → M) (Λ : LorentzGroup d) (x : SpaceTime d)
    (hf : Differentiable ℝ f) :
    derivOfTensor (fun x => Λ • f (Λ⁻¹ • x)) x =
    Λ • derivOfTensor f (Λ⁻¹ • x)
```

**`SpaceTime.derivOfTensor_toTensor_basis_repr`**, a lemma, [line 695](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L695).

```lean
lemma derivOfTensor_toTensor_basis_repr
    {f : SpaceTime d → M}
    (hf : Differentiable ℝ f) (x : SpaceTime d)
    (b : Tensor.ComponentIdx (Fin.append ![realLorentzTensor.Color.down] c)) :
    (Tensor.basis _).repr (Tensorial.toTensor (derivOfTensor f x)) b =
    ∂_ (Lorentz.CoVector.indexEquiv (ComponentIdx.prod b).1)
      (fun x => (Tensor.basis _).repr (Tensorial.toTensor (f x))
        (ComponentIdx.prod b).2) x
```

**`SpaceTime.derivOfTensor_eq_sum_tensor_basis`**, a lemma, [line 730](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L730).

> The expansion of `tensorDeriv` in terms of the tensor basis vector.

```lean
lemma derivOfTensor_eq_sum_tensor_basis
    {f : SpaceTime d → M} (hf : Differentiable ℝ f) (x : SpaceTime d) :
    derivOfTensor f x = ∑ b, ∂_ (CoVector.indexEquiv (ComponentIdx.prod b).1)
      (fun x => (Tensor.basis _).repr (toTensor (f x)) (ComponentIdx.prod b).2) x •
    toTensor.symm (Tensor.basis _ b)
```

### C.1. Derivatives of tensors for distributions

**`SpaceTime.derivOfDistTensor`**, a def, [line 747](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L747).

> The derivative of a tensor, as a tensor for distributions.

```lean
def derivOfDistTensor {M d} [NormedAddCommGroup M]
    [InnerProductSpace ℝ M] [FiniteDimensional ℝ M] :
    ((SpaceTime d) →d[ℝ] M) →ₗ[ℝ] ((SpaceTime d) →d[ℝ] Lorentz.CoVector d ⊗[ℝ] M)
```

**`SpaceTime.derivOfDistTensor_apply`**, a lemma, [line 777](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L777).

```lean
lemma derivOfDistTensor_apply {M d} [NormedAddCommGroup M]
    [InnerProductSpace ℝ M] [FiniteDimensional ℝ M] (f : (SpaceTime d) →d[ℝ] M)
    (ε : 𝓢(SpaceTime d, ℝ)) :
    derivOfDistTensor f ε = ∑ μ, (Lorentz.CoVector.basis μ) ⊗ₜ derivOfTempDist μ f ε
```

**`SpaceTime.derivOfDistTensor_equivariant`**, a lemma, [line 783](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L783).

```lean
lemma derivOfDistTensor_equivariant {M : Type} [NormedAddCommGroup M]
    [InnerProductSpace ℝ M] [FiniteDimensional ℝ M] [(realLorentzTensor d).Tensorial c M]
    (f : (SpaceTime d) →d[ℝ] M) (Λ : LorentzGroup d) :
    derivOfDistTensor (Λ • f) = Λ • derivOfDistTensor f
```

**`SpaceTime.derivOfDistTensor_toTensor_basis_repr`**, a lemma, [line 807](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean#L807).

```lean
lemma derivOfDistTensor_toTensor_basis_repr {M : Type} [NormedAddCommGroup M]
    [InnerProductSpace ℝ M] [FiniteDimensional ℝ M] [(realLorentzTensor d).Tensorial c M]
    {f : (SpaceTime d) →d[ℝ] M}
    (ε : 𝓢(SpaceTime d, ℝ))
    (b : Tensor.ComponentIdx (Fin.append ![realLorentzTensor.Color.down] c)) :
    (Tensor.basis _).repr (Tensorial.toTensor (derivOfDistTensor f ε)) b =
    (Tensor.basis _).repr (Tensorial.toTensor
    (derivOfTempDist (Lorentz.CoVector.indexEquiv (ComponentIdx.prod b).1) f ε))
    (ComponentIdx.prod b).2
```

## Depends on

- [Tensorial nature of Lorentz covectors](../../relativity/tensors/part-03/realtensor-covector-tensorial.md)
- [Derivatives on Space](../space/part-01/derivatives-basic.md)
- [Lorentz group actions related to SpaceTime](lorentzaction.md)
- [Time Derivatives](../time/derivatives.md)

## Sources

- [Physlib/SpaceAndTime/SpaceTime/Derivatives.lean at 3a61c790](https://github.com/leanprover-community/physlib/blob/3a61c790632fbb863b1a9a0f42cb9ff83a46af4f/Physlib/SpaceAndTime/SpaceTime/Derivatives.lean)
