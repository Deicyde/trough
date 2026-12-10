---
declaration: module
origin: cited
lean: LinearPMap.inner_map_polarization', LinearPMap.HasDenseDomain, LinearPMap.hasDenseDomain_def, LinearPMap.isStarNormal_def, LinearPMap.HasDenseDomain.closure, LinearPMap.closure_domain_le_domain_closure, LinearPMap.hasDenseDomain_iff_closure_hasDenseDomain, LinearPMap.HasDenseDomain.neg
statement: formalized
proof: formalized
---

# Unbounded operators (Basic)

The module `Physlib.QuantumMechanics.Operators.Basic`, [Physlib/QuantumMechanics/Operators/Basic.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean): 49 declarations, 17 with a docstring, 1 listed as significant.

## i. Overview

> The appropriate mathematical objects for discussing operators in non-relativistic quantum mechanics
> are partially-defined linear map (`LinearPMap`) between complex Hilbert spaces, `H →ₗ.[ℂ] H'`.
> An import class of operators in NRQM are those which are both densely defined and closable,
> which we refer to as \_unbounded\_. When `H = H'` operators may also be symmetric, self-adjoint or
> essentially self-adjoint (closure is self-adjoint).
>
> In this module we collect results on how the property `HasDenseDomain`, basic algebraic operations,
> closure, and adjoints interact.
>
> **Notes**
>
> - Naming convention : Definitions of `LinearPMap`s for quantum mechanical unbounded operators should
>     have a name of the form `[…]Operator` and notation should use calligraphic capital letters,
>     e.g. `mulOperator f` (`𝓜 f`) for the multiplication operator associated with the function `f`.

## ii. Key results

> Definitions
> - `HasDenseDomain` : An operator `U : H →ₗ.[ℂ] H'` has dense domain if `U.domain` is dense in `H`.
>
> Results
> - `adjoint_add_le_add_adjoint` : The inequality `U₁† + U₂† ≤ (U₁ + U₂)†` when `U₁ + U₂` has
>     dense domain.
> - `adjoint_compRestricted_le_compRestricted_adjoint` : The inequality `U† ∘ᵣ V† ≤ (V ∘ᵣ U)†`
>     when `V` and `V ∘ᵣ U` have dense domain.

## iv. References

> * Reed and Simon, Methods of Modern Mathematical Physics, Vol. I: Functional Analysis.
>   [ref: Reed1972]
> * Konrad Schmüdgen, Unbounded Self-Adjoint Operators on Hilbert Space. [ref: Schmudgen2012]

## A. Definitions

**`LinearPMap.HasDenseDomain`**, a def, [line 89](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L89).

> A LinearPMap `U` has dense domain iff `U.domain` is dense in `H`.

```lean
def HasDenseDomain (U : H →ₗ.[ℂ] H') : Prop
```

**`LinearPMap.hasDenseDomain_def`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L91).

```lean
lemma hasDenseDomain_def : U.HasDenseDomain ↔ Dense (U.domain : Set H)
```

**`LinearPMap.isStarNormal_def`**, a lemma, [line 93](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L93).

```lean
lemma isStarNormal_def [CompleteSpace H] : IsStarNormal T ↔ T† * T = T * T†
```

## B. Basic properties

### B.1. Dense domain

**`LinearPMap.HasDenseDomain.closure`**, a lemma, [line 103](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L103).

```lean
lemma HasDenseDomain.closure (h : U.HasDenseDomain) : U.closure.HasDenseDomain
```

**`LinearPMap.closure_domain_le_domain_closure`**, a lemma, [line 106](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L106).

```lean
lemma closure_domain_le_domain_closure (U : H →ₗ.[ℂ] H') : U.closure.domain ≤ U.domain.closure
```

**`LinearPMap.hasDenseDomain_iff_closure_hasDenseDomain`**, a lemma, [line 118](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L118).

```lean
lemma hasDenseDomain_iff_closure_hasDenseDomain : U.HasDenseDomain ↔ U.closure.HasDenseDomain
```

**`LinearPMap.HasDenseDomain.neg`**, a lemma, [line 121](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L121).

```lean
lemma HasDenseDomain.neg (h : U.HasDenseDomain) : (-U).HasDenseDomain
```

**`LinearPMap.HasDenseDomain.smul`**, a lemma, [line 123](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L123).

```lean
lemma HasDenseDomain.smul (h : U.HasDenseDomain) (c : ℂ) : (c • U).HasDenseDomain
```

**`LinearPMap.HasDenseDomain.add_of_le`**, a lemma, [line 125](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L125).

```lean
lemma HasDenseDomain.add_of_le (h₁ : U₁.HasDenseDomain) (h_le : U₁.domain ≤ U₂.domain) :
    (U₁ + U₂).HasDenseDomain
```

**`LinearPMap.HasDenseDomain.sub_of_le`**, a lemma, [line 129](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L129).

```lean
lemma HasDenseDomain.sub_of_le (h₁ : U₁.HasDenseDomain) (h_le : U₁.domain ≤ U₂.domain) :
    (U₁ - U₂).HasDenseDomain
```

**`LinearPMap.HasDenseDomain.sum_of_le`**, a lemma, [line 133](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L133).

```lean
lemma HasDenseDomain.sum_of_le
    {E : Submodule ℂ H} (hE : Dense (E : Set H)) (h : ∀ a, E ≤ (W a).domain) :
    (sum W).HasDenseDomain
```

**`LinearPMap.HasDenseDomain.pow`**, a lemma, [line 138](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L138).

```lean
lemma HasDenseDomain.pow
    (h : T.HasDenseDomain) (h_range : ∀ x : T.domain, T x ∈ T.domain) (n : ℕ) :
    (T ^ n).HasDenseDomain
```

**`LinearPMap.pow_hasDenseDomain_of_le`**, a lemma, [line 146](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L146).

```lean
lemma pow_hasDenseDomain_of_le
    {n : ℕ} (h : (T ^ n).HasDenseDomain) {k : ℕ} (hle : k ≤ n) : (T ^ k).HasDenseDomain
```

**`LinearPMap.HasDenseDomain.orthogonal_range`**, a lemma, [line 153](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L153).

> `U.rangeᗮ = U†.ker`
>
> c.f. `LinearMap.orthogonal_range` and `ContinuousLinearMap.orthogonal_range`

```lean
lemma HasDenseDomain.orthogonal_range [CompleteSpace H] (h : U.HasDenseDomain) :
    U.toFun.rangeᗮ = U†.toFun.ker.map U†.domain.subtype
```

**`LinearPMap.HasDenseDomain.orthogonal_adjoint_ker`**, a lemma, [line 165](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L165).

> `U†.kerᗮ = U.range.closure`

```lean
lemma HasDenseDomain.orthogonal_adjoint_ker [CompleteSpace H] [CompleteSpace H']
    (h : U.HasDenseDomain) :
    (U†.toFun.ker.map U†.domain.subtype)ᗮ = U.toFun.range.closure
```

### B.2. Closability

**`LinearPMap.IsClosed.closure_eq`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L174).

```lean
lemma IsClosed.closure_eq (h : U.IsClosed) : U.closure = U
```

**`LinearPMap.IsClosable.isClosed_iff`**, a lemma, [line 177](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L177).

```lean
lemma IsClosable.isClosed_iff (h : U.IsClosable) : U.IsClosed ↔ U.closure = U
```

**`LinearPMap.isClosable_of_exists_dense_formalAdjoint`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L181).

> A LinearPMap with densely-defined formal adjoint is closable.

```lean
lemma isClosable_of_exists_dense_formalAdjoint [CompleteSpace H] [CompleteSpace H']
    (h : U.HasDenseDomain) (h_fadj : ∃ U' : H' →ₗ.[ℂ] H, U'.HasDenseDomain ∧ U'.IsFormalAdjoint U) :
    U.IsClosable
```

**`LinearPMap.isClosable_of_zero`**, a lemma, [line 194](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L194).

> A zero LinearPMap (any domain) is closable.

```lean
lemma isClosable_of_zero (h_zero : ⇑U = 0) : U.IsClosable
```

**`LinearPMap.IsClosable.smul`**, a lemma, [line 203](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L203).

```lean
lemma IsClosable.smul (h : U.IsClosable) (c : ℂ) : (c • U).IsClosable
```

**`LinearPMap.IsClosable.smul_iff`**, a lemma, [line 220](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L220).

```lean
lemma IsClosable.smul_iff {c : ℂ} (hc : c ≠ 0) : (c • U).IsClosable ↔ U.IsClosable
```

**`LinearPMap.neg_eq_neg_one_smul`**, a lemma, [line 223](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L223).

```lean
lemma neg_eq_neg_one_smul (U : H →ₗ.[ℂ] H') : -U = (-1 : ℂ) • U
```

**`LinearPMap.IsClosable.neg`**, a lemma, [line 226](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L226).

```lean
lemma IsClosable.neg (h : U.IsClosable) : (-U).IsClosable
```

**`LinearPMap.closure_smul`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L228).

```lean
lemma closure_smul (U : H →ₗ.[ℂ] H') {c : ℂ} (hc : c ≠ 0) : (c • U).closure = c • U.closure
```

### B.3. Adjoints

**`LinearPMap.adjoint_one`**, a lemma, [line 254](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L254).

```lean
lemma adjoint_one [CompleteSpace H] : (1 : H →ₗ.[ℂ] H)† = 1
```

**`LinearPMap.adjoint_of_zero`**, a lemma, [line 261](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L261).

> The adjoint of a zero LinearPMap (any domain) is zero (domain `⊤`).

```lean
lemma adjoint_of_zero [CompleteSpace H] (h_zero : ⇑U = 0) : U† = 0
```

**`LinearPMap.adjoint_zero`**, a lemma, [line 271](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L271).

```lean
lemma adjoint_zero [CompleteSpace H] : (0 : H →ₗ.[ℂ] H')† = 0
```

**`LinearPMap.adjoint_smul`**, a lemma, [line 274](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L274).

```lean
lemma adjoint_smul [CompleteSpace H] (U : H →ₗ.[ℂ] H') {c : ℂ} (hc : c ≠ 0) :
    (c • U)† = conj c • U†
```

**`LinearPMap.adjoint_neg`**, a lemma, [line 286](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L286).

```lean
lemma adjoint_neg [CompleteSpace H] (U : H →ₗ.[ℂ] H') : (-U)† = -U†
```

**`LinearPMap.adjoint_antitone`**, a lemma, [line 289](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L289).

```lean
lemma adjoint_antitone [CompleteSpace H]
    (h₁₂ : U₁.HasDenseDomain ∨ ¬U₂.HasDenseDomain) (h_le : U₁ ≤ U₂) : U₂† ≤ U₁†
```

**`LinearPMap.adjoint_add_le_add_adjoint`**, a lemma, [line 307](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L307).

```lean
lemma adjoint_add_le_add_adjoint [CompleteSpace H]
    (U₁ U₂ : H →ₗ.[ℂ] H') (h₁₂ : (U₁ + U₂).HasDenseDomain) : U₁† + U₂† ≤ (U₁ + U₂)†
```

**`LinearPMap.adjoint_sub_le_sub_adjoint`**, a lemma, [line 323](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L323).

```lean
lemma adjoint_sub_le_sub_adjoint [CompleteSpace H]
    (U₁ U₂ : H →ₗ.[ℂ] H') (h₁₂ : (U₁ - U₂).HasDenseDomain) : U₁† - U₂† ≤ (U₁ - U₂)†
```

**`LinearPMap.adjoint_compRestricted_le_compRestricted_adjoint`**, a lemma, [line 328](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L328).

```lean
lemma adjoint_compRestricted_le_compRestricted_adjoint [CompleteSpace H] [CompleteSpace H']
    (hV : V.HasDenseDomain) (hVU : (V ∘ᵣ U).HasDenseDomain) : U† ∘ᵣ V† ≤ (V ∘ᵣ U)†
```

**`LinearPMap.adjoint_pow_le_pow_adjoint`**, a lemma, [line 341](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L341).

```lean
lemma adjoint_pow_le_pow_adjoint [CompleteSpace H] {n : ℕ} (h : (T ^ n).HasDenseDomain) :
    T† ^ n ≤ (T ^ n)†
```

### B.4. Continuity / boundedness

**`LinearMap.continuous_iff_bounded`**, a lemma, [line 358](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L358).

> `f : E →ₗ[𝕜] F` is continuous iff there exists `M > 0` s.t. `‖f x‖ ≤ M * ‖x‖` for all `x : E`.
>
> This is a (convenient) immediate consequence of
> `IsBoundedLinearMap.isLinearMap_and_continuous_iff_isBoundedLinearMap`.

```lean
lemma _root_.LinearMap.continuous_iff_bounded {𝕜 E F : Type*} [NontriviallyNormedField 𝕜]
    [SeminormedAddCommGroup E] [NormedSpace 𝕜 E] [SeminormedAddCommGroup F] [NormedSpace 𝕜 F]
    {f : E →ₗ[𝕜] F} : Continuous f ↔ ∃ M, 0 < M ∧ ∀ x : E, ‖f x‖ ≤ M * ‖x‖
```

**`LinearPMap.isClosable_of_continuous`**, a lemma, [line 366](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L366).

> Continuous operators are closable.

```lean
lemma isClosable_of_continuous (h : Continuous U) : U.IsClosable
```

**`LinearPMap.closure_domain_eq_domain_closure_of_continuous`**, a lemma, [line 380](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L380).

> A strengthening of `closure_domain_le_domain_closure` for continuous operators.

```lean
lemma closure_domain_eq_domain_closure_of_continuous [CompleteSpace H'] (h : Continuous U) :
    U.closure.domain = U.domain.closure
```

**`LinearPMap.isClosed_iff_isClosed_domain_of_continuous`**, a lemma, [line 407](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L407).

> A continuous operator is closed iff its domain is closed.

```lean
lemma isClosed_iff_isClosed_domain_of_continuous [CompleteSpace H'] (h : Continuous U) :
    U.IsClosed ↔ _root_.IsClosed (U.domain : Set H)
```

**`LinearPMap.IsClosed.isClosed_toFun_graph`**, a lemma, [line 416](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L416).

```lean
lemma IsClosed.isClosed_toFun_graph (hU : U.IsClosed) :
    _root_.IsClosed (U.toFun.graph : Set (U.domain × H'))
```

**`LinearPMap.IsClosed.continuous_of_isClosed_domain`**, a lemma, [line 433](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L433).

> The **closed graph theorem** for partial linear maps:
> a closed operator with closed domain is continuous.
>
> This follows immediately from `LinearMap.continuous_of_isClosed_graph`
> and the completeness of `H` and `H'`.

```lean
lemma IsClosed.continuous_of_isClosed_domain [CompleteSpace H] [CompleteSpace H']
    (hU : U.IsClosed) (h : _root_.IsClosed (U.domain : Set H)) :
    Continuous U
```

**`LinearPMap.IsClosable.add_continuous`**, a lemma, [line 440](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L440).

> Closability is preserved upon adding a continuous operator.

```lean
lemma IsClosable.add_continuous
    (h₁ : U₁.IsClosable) (h₂ : Continuous U₂) (h : U₁.domain ≤ U₂.domain) :
    (U₁ + U₂).IsClosable
```

**`LinearPMap.IsClosable.sub_continuous`**, a lemma, [line 459](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L459).

> Closability is preserved upon subtracting a continuous operator.

```lean
lemma IsClosable.sub_continuous
    (h₁ : U₁.IsClosable) (h₂ : Continuous U₂) (h : U₁.domain ≤ U₂.domain) : (U₁ - U₂).IsClosable
```

**`LinearPMap.IsClosed.add_continuous`**, a lemma, [line 464](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L464).

> Closedness is preserved upon adding a continuous operator.

```lean
lemma IsClosed.add_continuous [CompleteSpace H']
    (h₁ : U₁.IsClosed) (h₂ : Continuous U₂) (h : U₁.domain ≤ U₂.domain) : (U₁ + U₂).IsClosed
```

**`LinearPMap.IsClosed.sub_continuous`**, a lemma, [line 499](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L499).

> Closedness is preserved upon subtracting a continuous operator.

```lean
lemma IsClosed.sub_continuous [CompleteSpace H']
    (h₁ : U₁.IsClosed) (h₂ : Continuous U₂) (h : U₁.domain ≤ U₂.domain) : (U₁ - U₂).IsClosed
```

**`LinearPMap.adjoint_domain_of_continuous`**, a lemma, [line 503](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L503).

```lean
lemma adjoint_domain_of_continuous [CompleteSpace H] (h : Continuous U) : U†.domain = ⊤
```

**`LinearPMap.HasDenseDomain.adjoint_add_continuous`**, a lemma, [line 508](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L508).

```lean
lemma HasDenseDomain.adjoint_add_continuous [CompleteSpace H]
    (h₁ : T₁.HasDenseDomain) (h₂ : Continuous T₂) (h : T₁.domain ≤ T₂.domain) :
    (T₁ + T₂)† = T₁† + T₂†
```

**`LinearPMap.HasDenseDomain.adjoint_sub_continuous`**, a lemma, [line 531](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L531).

```lean
lemma HasDenseDomain.adjoint_sub_continuous [CompleteSpace H]
    (h₁ : T₁.HasDenseDomain) (h₂ : Continuous T₂) (h : T₁.domain ≤ T₂.domain) :
    (T₁ - T₂)† = T₁† - T₂†
```

## C. Polarization identities

**`LinearPMap.inner_map_polarization`**, a lemma, [line 542](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L542).

> The analogue of `inner_map_polarization` for LinearPMap.

```lean
lemma inner_map_polarization (x y : T.domain) :
    ⟪T y, x⟫_ℂ = (⟪T (x + y), ↑(x + y)⟫_ℂ - ⟪T (x - y), ↑(x - y)⟫_ℂ
      + I * ⟪T (x + I • y), ↑(x + I • y)⟫_ℂ - I * ⟪T (x - I • y), ↑(x - I • y)⟫_ℂ) / 4
```

**`LinearPMap.inner_map_polarization'`**, a theorem, [line 552](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean#L552). Listed as a significant result in [Theorems.txt](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/scripts/lint/exemptions/Theorems.txt).

> The analogue of `inner_map_polarization'` for LinearPMap.

```lean
theorem inner_map_polarization' (x y : T.domain) :
    ⟪T x, y⟫_ℂ = (⟪T (x + y), ↑(x + y)⟫_ℂ - ⟪T (x - y), ↑(x - y)⟫_ℂ
      - I * ⟪T (x + I • y), ↑(x + I • y)⟫_ℂ + I * ⟪T (x - I • y), ↑(x - I • y)⟫_ℂ) / 4
```

## Depends on

- [LinearPMap](../../../mathematics/formathlib/part-01/linearpmap.md)

## Proof depends on

- [Submodules of `E × F`](../../../mathematics/innerproductspace/submodule.md)

## Sources

- [Physlib/QuantumMechanics/Operators/Basic.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/QuantumMechanics/Operators/Basic.lean)
