---
declaration: module
origin: cited
lean: GeneralizedKronecker.generalizedKroneckerDelta_eq_zero_of_lt, GeneralizedKronecker.generalizedKroneckerDelta_five_eq_sum_perm, GeneralizedKronecker.perm_fin5_fiber_split
statement: formalized
proof: formalized
---

# Generalized Kronecker deltas and symmetric-group coset decompositions

The module `PhyslibAlpha.Mathematics.GeneralizedKronecker`, [PhyslibAlpha/Mathematics/GeneralizedKronecker.lean](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GeneralizedKronecker.lean): 3 declarations, 3 with a docstring; 11 private, not shown.

> Pigeonhole vanishing of the generalized Kronecker delta for `n < k`, and coset decompositions of
> the permutation groups `S_4` and `S_5`.

## i. Overview

> The generalized Kronecker delta `δ^{a_0 … a_{k-1}}_{b_0 … b_{k-1}}` of `k` spacetime indices is the
> determinant of the Kronecker matrix of the labelings `a, b : Fin k → Fin n`; it is
> `KroneckerDelta.generalizedKroneckerDelta` of `Physlib.Mathematics.KroneckerDelta`, used here as
> is. In `n` dimensions it vanishes identically whenever `n < k`, by the pigeonhole principle: two
> of the `k` indices must coincide, and the determinant has two equal rows. This module proves that
> vanishing and the symmetric-group coset splits that organise a permutation sum into explicit index
> pairings. Only the latter are specific to this file; the delta itself is reused, not restated.

## ii. Key results

> - `generalizedKroneckerDelta_eq_zero_of_lt` : the delta of `k` indices vanishes in dimension
>   `n < k`.
> - `generalizedKroneckerDelta_five_eq_sum_perm` : the five-index delta rewritten as a signed sum
>   over `S_5`.
> - `perm_fin4_split` : the six pairing terms of a doubly antisymmetric `S_4` permutation sum.
> - `perm_fin5_fiber_split` : the coset split of an antisymmetric permutation sum on `S_5` into
>   signed index pairings on the four remaining coordinates.

## iv. References

> * Cornelius Lanczos, *A Remarkable Property of the Riemann-Christoffel Tensor in Four Dimensions*,
>   *Annals of Mathematics* 39, pp. 842-850 (1938). [ref: Lanczos1938]
> * David Lovelock, *The Einstein Tensor and Its Generalizations*, *Journal of Mathematical Physics*
>   12, pp. 498-501 (1971), Sec. 2-3. [ref: Lovelock1971]
> * David Lovelock, *The Four-Dimensionality of Space and the Einstein Tensor*, *Journal of
>   Mathematical Physics* 13, pp. 874-876 (1972). [ref: Lovelock1972]
> * T. Padmanabhan and D. Kothawala, *Lanczos-Lovelock Models of Gravity*, *Physics Reports* (2013),
>   Sec. 2-3 (https://arxiv.org/pdf/1302.2151#page=4). [ref: PadmanabhanKothawala2013]

## A. Dimensional vanishing of the generalized Kronecker delta

> The `k`-index generalized Kronecker delta antisymmetrizes `k` spacetime indices, so it vanishes
> identically whenever the spacetime dimension `n` is smaller than `k`.

**`GeneralizedKronecker.generalizedKroneckerDelta_eq_zero_of_lt`**, a lemma, [line 91](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GeneralizedKronecker.lean#L91).

> Pigeonhole vanishing of the generalized Kronecker delta: in dimension `n < k`, any `k`-index
> generalized Kronecker delta vanishes identically.

```lean
lemma generalizedKroneckerDelta_eq_zero_of_lt {n k : ℕ} (h : n < k) (a b : Fin k → Fin n) :
    KroneckerDelta.generalizedKroneckerDelta a b = 0
```

**`GeneralizedKronecker.generalizedKroneckerDelta_five_eq_sum_perm`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GeneralizedKronecker.lean#L99).

> Reindexing a 5-index generalized Kronecker delta `δ^{i a b c d}_{j e f g h}` by permutation
> inversion isolates the fiber condition `p 0 ↦ j` from the four tensor contraction indices.

```lean
lemma generalizedKroneckerDelta_five_eq_sum_perm {n : ℕ} (i j a b c d e f g h : Fin n) :
    KroneckerDelta.generalizedKroneckerDelta ![i, a, b, c, d] ![j, e, f, g, h] =
      ∑ p : Perm (Fin 5), (Perm.sign p : ℤ) *
        (if ![i, a, b, c, d] (p 0) = j then 1 else 0) *
        ((if ![i, a, b, c, d] (p 1) = e then 1 else 0) *
         (if ![i, a, b, c, d] (p 2) = f then 1 else 0) *
         (if ![i, a, b, c, d] (p 3) = g then 1 else 0) *
         (if ![i, a, b, c, d] (p 4) = h then 1 else 0))
```

## B. Antisymmetric coset decompositions of `S_4` and `S_5`

> Splitting `S_5` by cosets of `S_4` turns the 120-term five-index Lovelock contraction into the
> five explicit curvature invariants forming the Lanczos tensor `H^i_j`. The helper
> `perm_fin4_split` factors each pair-antisymmetric `S_4` contraction into six signed index
> pairings.

**`GeneralizedKronecker.perm_fin5_fiber_split`**, a lemma, [line 229](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GeneralizedKronecker.lean#L229).

> Coset fiber decomposition of the alternating permutation sum on `S_5` isolating index `p 0 = k`
> into six signed curvature pairings on the remaining four coordinates.

```lean
lemma perm_fin5_fiber_split (k : Fin 5) (F : Fin 5 → Fin 5 → Fin 5 → Fin 5 → ℝ)
    (h12 : ∀ a b c d, F a b c d = -F b a c d)
    (h34 : ∀ a b c d, F a b c d = -F a b d c) :
    (∑ q : Perm (Fin 4),
      ((Perm.sign (Perm.decomposeFin.symm (k, q)) : ℤ) : ℝ) *
        F (Perm.decomposeFin.symm (k, q) 1) (Perm.decomposeFin.symm (k, q) 2)
          (Perm.decomposeFin.symm (k, q) 3) (Perm.decomposeFin.symm (k, q) 4))
      = ((if k = 0 then (1 : ℝ) else -1)) * 4 *
        (let s := fun m : Fin 4 => Equiv.swap 0 k m.succ
         F (s 0) (s 1) (s 2) (s 3) - F (s 0) (s 2) (s 1) (s 3) + F (s 0) (s 3) (s 1) (s 2)
           + F (s 1) (s 2) (s 0) (s 3) - F (s 1) (s 3) (s 0) (s 2)
           + F (s 2) (s 3) (s 0) (s 1))
```

## Depends on

- [Kronecker delta](../../../physlib/mathematics/kroneckerdelta/basic.md)

## Sources

- [PhyslibAlpha/Mathematics/GeneralizedKronecker.lean at aca50c2e](https://github.com/leanprover-community/physlib/blob/aca50c2edfa07de64dd422beacd8e35d683a9228/PhyslibAlpha/Mathematics/GeneralizedKronecker.lean)
