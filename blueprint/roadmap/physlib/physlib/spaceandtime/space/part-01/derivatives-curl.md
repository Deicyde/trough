---
declaration: module
origin: cited
lean: Space.curl, Space.curl_zero, Space.curl_const, Space.curl_add, Space.curl_smul, Space.curl_neg, Space.curl_sub, Space.curl_linear_map
statement: formalized
proof: formalized
---

# Curl on Space

The module `Physlib.SpaceAndTime.Space.Derivatives.Curl`, [Physlib/SpaceAndTime/Space/Derivatives/Curl.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean): 33 declarations, 15 with a docstring; 10 private, not shown.

## i. Overview

> In this module we define the curl of functions and distributions on 3-dimensional
> space `Space 3`.
>
> We also prove some basic vector-identities involving of the curl operator.

## ii. Key results

> - `curl` : The curl operator on functions from `Space 3` to `EuclideanSpace ℝ (Fin 3)`.
> - `distCurl` : The curl operator on distributions from `Space 3` to `EuclideanSpace ℝ (Fin 3)`.
> - `div_of_curl_eq_zero` : The divergence of the curl of a function is zero.
> - `exists_curl_of_div_zero` : A divergence-free `C¹` vector field admits a differentiable
>   vector potential whose curl equals the field.
> - `exists_curl_of_div_zero_contDiff` : For finite or infinite order `n ≥ 1`, a divergence-free
>   `Cⁿ` spatial field admits a `Cⁿ` vector potential.
> - `exists_grad_of_curl_zero_contDiff` : For finite or infinite order `n ≥ 1`, a curl-free
>   `Cⁿ` spatial field admits a scalar potential of differentiability order `n + 1`.
> - `exists_curl_of_div_zero_time_dependent` : For any finite or infinite differentiability order
>   `n ≥ 1`, a jointly `Cⁿ` time-dependent vector field that is divergence-free at each time admits
>   a vector potential that is jointly `Cⁿ` in time and space.
> - `exists_grad_of_curl_zero_time_dependent` : For any finite or infinite order `n ≥ 1`, a jointly
>   `Cⁿ` field with zero spatial curl at each time admits a jointly `Cⁿ` scalar potential that
>   vanishes at the spatial origin at each time.
> - `eq_of_grad_eq_time_dependent` : Spatial gradients and values at the origin determine a
>   time-dependent scalar potential that is differentiable on each time slice.
> - `distDeriv_comm_of_distCurl_zero` : The component derivatives of a curl-free tempered field
>   are symmetric.
> - `distCurl_distGrad_eq_zero` : The curl of the gradient of a distribution is zero.
> - `distDiv_distCurl_eq_zero` : The divergence of the curl of a vector-valued tempered
>   distribution is zero.
> - `curl_eq_sum_leviCivitaSymbol` : The components of the curl as a contraction with the
>   Levi-Civita symbol.
> - `div_cross` : Vector calculus identity `∇ ⬝ (f × g) = ⟪g, ∇ ⨯ f⟫ - ⟪f, ∇ ⨯ g⟫`.

## iv. References

> * None.

## A. The curl on functions

**`Space.curl`**, a def, [line 95](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L95).

> The vector calculus operator `curl`.

```lean
noncomputable def curl (f : Space → EuclideanSpace ℝ (Fin 3)) :
    Space → EuclideanSpace ℝ (Fin 3)
```

### A.1. The curl on the zero function

**`Space.curl_zero`**, a lemma, [line 113](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L113).

```lean
lemma curl_zero : ∇ ⨯ (0 : Space → EuclideanSpace ℝ (Fin 3)) = 0
```

### A.2. The curl on a constant function

**`Space.curl_const`**, a lemma, [line 126](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L126).

```lean
lemma curl_const : ∇ ⨯ (fun _ : Space => v₃) = 0
```

### A.3. Basic operations on curl

**`Space.curl_add`**, a lemma, [line 139](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L139).

```lean
lemma curl_add (f1 f2 : Space → EuclideanSpace ℝ (Fin 3))
    (hf1 : Differentiable ℝ f1) (hf2 : Differentiable ℝ f2) :
    ∇ ⨯ (f1 + f2) = ∇ ⨯ f1 + ∇ ⨯ f2
```

**`Space.curl_smul`**, a lemma, [line 152](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L152).

```lean
lemma curl_smul (f : Space → EuclideanSpace ℝ (Fin 3)) (k : ℝ)
    (hf : Differentiable ℝ f) :
    ∇ ⨯ (k • f) = k • ∇ ⨯ f
```

**`Space.curl_neg`**, a lemma, [line 162](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L162).

```lean
lemma curl_neg (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : Differentiable ℝ f) :
    ∇ ⨯ (-f) = -∇ ⨯ f
```

**`Space.curl_sub`**, a lemma, [line 167](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L167).

```lean
lemma curl_sub (f1 f2 : Space → EuclideanSpace ℝ (Fin 3))
    (hf1 : Differentiable ℝ f1) (hf2 : Differentiable ℝ f2) :
    ∇ ⨯ (f1 - f2) = ∇ ⨯ f1 - ∇ ⨯ f2
```

### A.4. The curl of a linear map is a linear map

**`Space.curl_linear_map`**, a lemma, [line 181](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L181).

```lean
lemma curl_linear_map (f : W → Space 3 → EuclideanSpace ℝ (Fin 3))
    (hf : ∀ w, Differentiable ℝ (f w))
    (hf' : IsLinearMap ℝ f) :
    IsLinearMap ℝ (fun w => ∇ ⨯ (f w))
```

### A.5. Preliminary lemmas about second derivatives

**`Space.deriv_coord_2nd_add`**, a lemma, [line 200](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L200).

> Second derivatives distribute coordinate-wise over addition (all three components for div).

```lean
lemma deriv_coord_2nd_add (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 2 f) :
    ∂[i] (fun x => ∂[u] (fun x => f x u) x + (∂[v] (fun x => f x v) x + ∂[w] (fun x => f x w) x)) =
    (∂[i] (∂[u] (fun x => f x u))) + (∂[i] (∂[v] (fun x => f x v))) +
    (∂[i] (∂[w] (fun x => f x w)))
```

**`Space.deriv_coord_2nd_sub`**, a lemma, [line 212](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L212).

> Second derivatives distribute coordinate-wise over subtraction (two components for curl).

```lean
lemma deriv_coord_2nd_sub (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 2 f) :
    ∂[u] (fun x => ∂[v] (fun x => f x w) x - ∂[w] (fun x => f x v) x) =
    (∂[u] (∂[v] (fun x => f x w))) - (∂[u] (∂[w] (fun x => f x v)))
```

### A.6. The div of a curl is zero

**`Space.div_of_curl_eq_zero`**, a lemma, [line 228](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L228).

```lean
lemma div_of_curl_eq_zero (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 2 f) :
    ∇ ⬝ (∇ ⨯ f) = 0
```

### A.7. The curl of a grad is zero

**`Space.curl_of_grad_eq_zero`**, a lemma, [line 250](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L250).

```lean
lemma curl_of_grad_eq_zero (f : Space → ℝ) (hf : ContDiff ℝ 2 f) :
    ∇ ⨯ (∇ f) = 0
```

### A.8. The curl of a curl

**`Space.curl_of_curl`**, a lemma, [line 264](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L264).

```lean
lemma curl_of_curl (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 2 f) :
    ∇ ⨯ (∇ ⨯ f) = ∇ (∇ ⬝ f) - Δᵥ f
```

> ### A.9. A divergence-free field is a curl
>
> We now prove that if the divergence of a function is zero,
> then it is equal to the curl of some function.
>
> This proof is involved, thus we have split it up into private definitions and lemmas.
> The proof is by explicit construction. If `f` has divergence zero,
> then we construct
> ```
> ∫ t in 0..1, (t • x) ⨯ f (t • x)
> ```
> and show that the negative curl of this is equal to `f`.
>
> We call the integrand of this function the `homotopyOperatorIntegrand`.
> We build API around this to help in our proof.
>
> We extend this result to time-dependent vector fields, preserving joint
> continuous differentiability in time and space for any finite or infinite
> differentiability order `n ≥ 1`.

**`Space.eq_neg_curl_of_div_zero`**, a lemma, [line 511](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L511).

```lean
lemma eq_neg_curl_of_div_zero (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 1 f)
    (hdiv : ∇ ⬝ f = 0) :
    f = - curl (fun x => ∫ (t : ℝ) in 0..1, (t • basis.repr x) ⨯ₑ₃ f (t • x) ∂(volume))
```

**`Space.exists_curl_of_div_zero_time_dependent`**, a lemma, [line 563](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L563).

> For any finite or infinite differentiability order `n ≥ 1`, a time-dependent
> vector field that is jointly `Cⁿ` in time and space and divergence-free at each
> time admits a jointly `Cⁿ` vector potential whose spatial curl equals the field
> at each time.

```lean
lemma exists_curl_of_div_zero_time_dependent {n : ENat} (hn : 1 ≤ n)
    (f : Time → Space → EuclideanSpace ℝ (Fin 3))
    (hf : ContDiff ℝ n ↿f)
    (hdiv : ∀ t : Time, ∇ ⬝ (f t) = 0) :
    ∃ g : Time → Space → EuclideanSpace ℝ (Fin 3),
      (∀ t : Time, f t = curl (g t)) ∧ ContDiff ℝ n ↿g
```

**`Space.exists_curl_of_div_zero_contDiff`**, a lemma, [line 591](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L591).

> A divergence-free spatial field of finite or infinite order `n ≥ 1` admits a
> `Cⁿ` vector potential.

```lean
lemma exists_curl_of_div_zero_contDiff {n : ENat} (hn : 1 ≤ n)
    (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ n f) (hdiv : div f = 0) :
    ∃ A : Space → EuclideanSpace ℝ (Fin 3), f = curl A ∧ ContDiff ℝ n A
```

**`Space.exists_curl_of_div_zero`**, a lemma, [line 598](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L598).

```lean
lemma exists_curl_of_div_zero (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 1 f)
    (hdiv : ∇ ⬝ f = 0) :
    ∃ g : Space → EuclideanSpace ℝ (Fin 3), f = curl g ∧ Differentiable ℝ g
```

> ### A.10. A curl-free field is a gradient
>
> We show that if the curl of a function is zero, then it is equal to the gradient of some function.
> The key lemma here is
> `Convex.exists_forall_hasFDerivAt_of_fderiv_symmetric`, which is
> a more general version of this result in Mathlib. We turn this here into something
> more familiar, to the physicists via `deriv_comm_of_curl_zero`.
>
> For any finite or infinite order `n ≥ 1`, a time-dependent vector field that is jointly `Cⁿ`
> in time and space and curl-free at each time admits a jointly `Cⁿ` scalar potential.
> Integrating from the spatial origin gives a potential with `φ t 0 = 0` at every time.
> To see why this normalisation makes the potential unique, observe that two differentiable
> potentials with the same spatial gradient differ by a constant on each time slice. This constant
> vanishes if both potentials are zero at the origin.

**`Space.deriv_comm_of_curl_zero`**, a lemma, [line 623](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L623).

```lean
lemma deriv_comm_of_curl_zero (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : Differentiable ℝ f)
    (hcurl : curl f = 0) (x : Space) (i j : Fin 3) :
    ∂[i] f x j = ∂[j] f x i
```

**`Space.exists_grad_of_curl_zero`**, a lemma, [line 652](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L652).

```lean
lemma exists_grad_of_curl_zero (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : Differentiable ℝ f)
    (hcurl : curl f = 0) : ∃ g : Space → ℝ, f = grad g ∧ Differentiable ℝ g
```

**`Space.eq_grad_integral_of_curl_zero`**, a lemma, [line 706](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L706).

> A constructive form of the statement that if the curl of a function is zero,
> then it is equal to the grad of another function.
>
> In the context of e.g. electromagnetism the potential given by this lemma corresponds
> to that defined by the work done to move a unit charge from the origin to the
> point `x` along a straight line.

```lean
lemma eq_grad_integral_of_curl_zero (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ 1 f)
    (hcurl : curl f = 0) :
    f = grad (fun x => ∫ t in (0 : ℝ)..1, ⟪f (t • x), basis.repr x⟫_ℝ ∂(volume))
```

**`Space.exists_grad_of_curl_zero_time_dependent`**, a lemma, [line 722](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L722).

> For any finite or infinite differentiability order `n ≥ 1`, a time-dependent vector field
> that is jointly `Cⁿ` in time and space and curl-free at each time admits a jointly `Cⁿ` scalar
> potential whose spatial gradient equals the field and whose value at the origin is zero
> at each time.

```lean
lemma exists_grad_of_curl_zero_time_dependent {n : ENat} (hn : 1 ≤ n)
    (f : Time → Space → EuclideanSpace ℝ (Fin 3))
    (hf : ContDiff ℝ n ↿f)
    (hcurl : ∀ t : Time, curl (f t) = 0) :
    ∃ φ : Time → Space → ℝ,
      (∀ t : Time, f t = grad (φ t)) ∧ ContDiff ℝ n ↿φ ∧ ∀ t, φ t 0 = 0
```

**`Space.exists_grad_of_curl_zero_contDiff`**, a lemma, [line 747](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L747).

> A curl-free spatial field of finite or infinite order `n ≥ 1` admits a scalar potential
> of order `n + 1` that vanishes at the origin.

```lean
lemma exists_grad_of_curl_zero_contDiff {n : ENat} (hn : 1 ≤ n)
    (f : Space → EuclideanSpace ℝ (Fin 3)) (hf : ContDiff ℝ n f) (hcurl : curl f = 0) :
    ∃ φ : Space → ℝ, f = grad φ ∧ ContDiff ℝ (n + 1) φ ∧ φ 0 = 0
```

**`Space.eq_of_grad_eq_time_dependent`**, a lemma, [line 767](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L767).

> Two time-dependent scalar potentials that are spatially differentiable at each time are
> equal if their spatial gradients agree and they agree at the origin at each time.

```lean
lemma eq_of_grad_eq_time_dependent {d : ℕ} {φ ψ : Time → Space d → ℝ}
    (hφ : ∀ t, Differentiable ℝ (φ t)) (hψ : ∀ t, Differentiable ℝ (ψ t))
    (hgrad : ∀ t, grad (φ t) = grad (ψ t)) (hzero : ∀ t, φ t 0 = ψ t 0) : φ = ψ
```

### A.11. The curl in terms of the Levi-Civita symbol

**`Space.curl_eq_sum_leviCivitaSymbol`**, a lemma, [line 786](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L786).

> The components of the curl as a contraction with the Levi-Civita symbol,
> `(∇ ⨯ f) x i = ∑ j k, ε_{ijk} ∂[j] fₖ x`.

```lean
lemma curl_eq_sum_leviCivitaSymbol (f : Space → EuclideanSpace ℝ (Fin 3))
    (x : Space) (i : Fin 3) :
    (∇ ⨯ f) x i = ∑ j, ∑ k, (leviCivitaSymbol ![i, j, k] : ℝ) * ∂[j] (fun y => f y k) x
```

### A.12. Divergence of a cross product

**`Space.div_cross`**, a lemma, [line 804](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L804).

> Vector calculus identity `∇ ⬝ (f × g) = ⟪g, ∇ ⨯ f⟫ - ⟪f, ∇ ⨯ g⟫` on `Space 3`.

```lean
lemma div_cross (f g : Space 3 → EuclideanSpace ℝ (Fin 3))
    (hf : Differentiable ℝ f) (hg : Differentiable ℝ g) (x : Space 3) :
    (∇ ⬝ (fun y => f y ⨯ₑ₃ g y)) x =
      inner ℝ (g x) ((∇ ⨯ f) x) - inner ℝ (f x) ((∇ ⨯ g) x)
```

## B. The curl on distributions

**`Space.distCurl`**, a def, [line 841](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L841).

> The curl of a distribution `Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))` as a distribution
> `Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))`.

```lean
noncomputable def distCurl : (Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))) →ₗ[ℝ]
    (Space) →d[ℝ] (EuclideanSpace ℝ (Fin 3))
```

### B.1. The components of the curl

**`Space.distCurl_coord_apply`**, a lemma, [line 874](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L874).

```lean
lemma distCurl_coord_apply {i : Fin 3}
    (f : Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))) (η : 𝓢(Space, ℝ)) :
    (∇ᵈ ⨯ f) η i = - f (SchwartzMap.evalCLM ℝ Space ℝ (basis (i+2)) (fderivCLM ℝ Space ℝ η)) (i+1)
    + f (SchwartzMap.evalCLM ℝ Space ℝ (basis (i+1)) (fderivCLM ℝ Space ℝ η)) (i+2)
```

**`Space.distCurl_apply_one`**, a lemma, [line 880](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L880).

```lean
lemma distCurl_apply_one (f : Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))) (η : 𝓢(Space, ℝ)) :
    (∇ᵈ ⨯ f) η 1 = - f (SchwartzMap.evalCLM ℝ Space ℝ (basis 0) (fderivCLM ℝ Space ℝ η)) 2
    + f (SchwartzMap.evalCLM ℝ Space ℝ (basis 2) (fderivCLM ℝ Space ℝ η)) 0
```

**`Space.distCurl_apply_two`**, a lemma, [line 885](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L885).

```lean
lemma distCurl_apply_two (f : Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))) (η : 𝓢(Space, ℝ)) :
    (∇ᵈ ⨯ f) η 2 = - f (SchwartzMap.evalCLM ℝ Space ℝ (basis 1) (fderivCLM ℝ Space ℝ η)) 0
    + f (SchwartzMap.evalCLM ℝ Space ℝ (basis 0) (fderivCLM ℝ Space ℝ η)) 1
```

### B.2. Basic equalities

**`Space.distCurl_apply`**, a lemma, [line 896](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L896).

```lean
lemma distCurl_apply (f : Space →d[ℝ] (EuclideanSpace ℝ (Fin 3))) (η : 𝓢(Space, ℝ)) :
    (∇ᵈ ⨯ f) η = WithLp.toLp 2 fun i =>
      - f (SchwartzMap.evalCLM ℝ Space ℝ (basis (i+2)) (fderivCLM ℝ Space ℝ η)) (i+1)
      + f (SchwartzMap.evalCLM ℝ Space ℝ (basis (i+1)) (fderivCLM ℝ Space ℝ η)) (i+2)
```

### B.3. The curl of a grad is zero

**`Space.distCurl_distGrad_eq_zero`**, a lemma, [line 911](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L911).

> The curl of a grad is equal to zero.

```lean
lemma distCurl_distGrad_eq_zero (f : (Space) →d[ℝ] ℝ) :
    ∇ᵈ ⨯ (∇ᵈ f) = 0
```

### B.4. The div of a curl is zero

**`Space.distDiv_distCurl_eq_zero`**, a lemma, [line 929](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L929).

> The distributional divergence of the curl of a vector-valued tempered distribution is zero.

```lean
lemma distDiv_distCurl_eq_zero (f : Space →d[ℝ] EuclideanSpace ℝ (Fin 3)) :
    ∇ᵈ ⬝ (∇ᵈ ⨯ f) = 0
```

### B.5. Symmetry of derivatives of a curl-free field

**`Space.distDeriv_comm_of_distCurl_zero`**, a lemma, [line 944](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean#L944).

> The coordinate derivatives of a curl-free tempered vector field are symmetric.

```lean
lemma distDeriv_comm_of_distCurl_zero (f : Space →d[ℝ] EuclideanSpace ℝ (Fin 3))
    (hf : distCurl f = 0) (η : 𝓢(Space, ℝ)) (i j : Fin 3) :
    distDeriv i f η j = distDeriv j f η i
```

## Depends on

- [The Levi-Civita symbol in general dimension](../../../mathematics/levicivita/basic.md)
- [The Laplacian operator on `Space d`](derivatives-laplacian.md)

## Proof depends on

- [Parametric Integration](../../../mathematics/calculus/parametricintegration.md)
- [The cross product on Euclidean vectors in three dimensions](crossproduct.md)

## Sources

- [Physlib/SpaceAndTime/Space/Derivatives/Curl.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/SpaceAndTime/Space/Derivatives/Curl.lean)
