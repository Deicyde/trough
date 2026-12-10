---
declaration: module
origin: cited
lean: LinearMap.flip_apply_eq_dualBasis, LinearMap.IsPerfPair.of_basis
statement: formalized
proof: formalized
---

# Pairings with dual bases

The module `Physlib.Mathematics.ForMathlib.PerfectPairing`, [Physlib/Mathematics/ForMathlib/PerfectPairing.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/PerfectPairing.lean): 2 declarations, 2 with a docstring.

> A pairing for which two bases are dual identifies one basis with Mathlib's dual basis of the
> other, and is perfect.

## i. Overview

> A pairing `p : M →ₗ[R] N →ₗ[R] R` pairs a vector of `M` with a vector of `N`, as the contraction
> `u^μ α_μ` pairs a Lorentz vector with a covector. Bases `b` of `M` and `b'` of `N` are dual under
> `p` when `p (b μ) (b' ν) = δ_μν`, as the basis `e_μ` of vectors and the basis `e^ν` of covectors
> are dual under the contraction.
>
> Read as a linear form on `M`, `b' ν` is then Mathlib's dual basis `b.dualBasis ν`
> (`LinearMap.flip_apply_eq_dualBasis`). So `p` is perfect: it identifies `M` with the linear forms on
> `N` and `N` with the linear forms on `M` (`LinearMap.IsPerfPair.of_basis`).
>
> Mathlib proves a pairing perfect from the maps it induces: bijective into the dual of a reflexive
> module (`LinearMap.IsPerfPair.of_bijective`), or injective both ways over a field in finite
> dimension (`LinearMap.IsPerfPair.of_injective`). It does not prove it from a pair of dual bases,
> which is how a pairing such as the contraction of `e_μ` with `e^ν` is usually given. This file gives
> that step, over any commutative ring.

## ii. Key results

> - `LinearMap.flip_apply_eq_dualBasis` : for bases dual under `p`, `p.flip (b' ν)` is
>   `b.dualBasis ν`.
> - `LinearMap.IsPerfPair.of_basis` : a pairing for which two bases are dual is perfect.

## iv. References

> None.

## A. Pairings with dual bases

**`LinearMap.flip_apply_eq_dualBasis`**, a lemma, [line 65](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/PerfectPairing.lean#L65).

> For bases `b` and `b'` dual under `p`, `p (b μ) (b' ν) = δ_μν`, the linear form `p.flip (b' ν)`
> is Mathlib's dual basis `b.dualBasis ν`.

```lean
lemma flip_apply_eq_dualBasis (p : M →ₗ[R] N →ₗ[R] R) (b : Module.Basis ι R M)
    (b' : Module.Basis ι R N) (h : ∀ μ ν, p (b μ) (b' ν) = if μ = ν then 1 else 0) (ν : ι) :
    p.flip (b' ν) = b.dualBasis ν
```

**`LinearMap.IsPerfPair.of_basis`**, a lemma, [line 71](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/PerfectPairing.lean#L71).

> A pairing `p` for which bases `b` and `b'` are dual, `p (b μ) (b' ν) = δ_μν`, is perfect.

```lean
lemma IsPerfPair.of_basis (p : M →ₗ[R] N →ₗ[R] R) (b : Module.Basis ι R M)
    (b' : Module.Basis ι R N) (h : ∀ μ ν, p (b μ) (b' ν) = if μ = ν then 1 else 0) :
    p.IsPerfPair
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/PerfectPairing.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/PerfectPairing.lean)
