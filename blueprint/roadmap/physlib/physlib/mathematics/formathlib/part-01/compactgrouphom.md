---
declaration: module
origin: cited
lean: isClosed_conjugatesOf, eq_one_of_eventually_isConj_pow, MonoidHom.map_eq_one_of_eventually_isConj_pow, Matrix.SpecialLinearGroup.transvection_pow, Matrix.SpecialLinearGroup.diag2n_mul_transvection_mul_inv, Matrix.SpecialLinearGroup.isConj_transvection_pow, Matrix.SpecialLinearGroup.map_transvection_eq_one, Matrix.SL2.monoidHom_eq_one
statement: formalized
proof: formalized
---

# Homomorphisms into compact groups

The module `Physlib.Mathematics.ForMathlib.CompactGroupHom`, [Physlib/Mathematics/ForMathlib/CompactGroupHom.lean](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean): 10 declarations (1 instance with no name), 9 with a docstring.

> A group homomorphism into a compact Hausdorff group sends every element conjugate to its own
> powers to `1`, which makes every such homomorphism out of `SL(2, ℝ)` or `SL(2, ℂ)` trivial.

## i. Overview

> In a compact group the powers `x ^ n` of an element return arbitrarily close to `1`, and in a
> compact Hausdorff group the conjugacy class of `x` is closed. So if `x` is conjugate to `x ^ n`
> for all large `n`, then `x` is conjugate to `1`, that is `x = 1` (A). A group homomorphism
> preserves conjugacy, so it sends an element conjugate to its large powers to `1`, whether or not
> it is continuous.
>
> In `SL(ι, F)` the transvection `1 + b • E i j` has `n`-th power `1 + (n * b) • E i j`, and the
> diagonal matrix with entries `a` and `a⁻¹` in positions `i` and `j` conjugates it to
> `1 + (a * a * b) • E i j`. A transvection is therefore conjugate to its `n`-th power whenever `n`
> is a non-zero square in `F` (B).
>
> When `F` has characteristic zero and every natural number is a square in `F`, as for `ℝ` and `ℂ`,
> a homomorphism from `SL(ι, F)` to a compact Hausdorff group sends every transvection to `1`. The
> transvections generate `SL(2, F)`, so every such homomorphism out of `SL(2, F)` is trivial (C).
>
> The unitary group `U(n)` is a compact Hausdorff group (D), so `SL(2, ℝ)` and `SL(2, ℂ)` have no
> non-trivial homomorphism to `U(n)`: they have no non-trivial finite-dimensional unitary
> representation, continuous or not. Groups with no non-trivial continuous homomorphism to a
> compact group were named *minimally almost periodic* by von Neumann.

## ii. Key results

> - `eq_one_of_eventually_isConj_pow` : in a compact Hausdorff group, an element conjugate to all
>   its large powers is `1`.
> - `MonoidHom.map_eq_one_of_eventually_isConj_pow` : a homomorphism to a compact Hausdorff group
>   sends an element conjugate to all its large powers to `1`.
> - `Matrix.SpecialLinearGroup.isConj_transvection_pow` : a transvection is conjugate to its `n`-th
>   power when `n` is a non-zero square.
> - `Matrix.SL2.monoidHom_eq_one` : every homomorphism from `SL(2, F)` to a compact Hausdorff group
>   is trivial.
> - `Matrix.isCompact_unitaryGroup` : the unitary group is compact.

## iv. References

> * J. von Neumann and E. P. Wigner, *Minimally almost periodic groups*, Annals of Mathematics 41
>   (1940), 746–750. [ref: von\_neumann\_wigner\_1940]

## A. Elements conjugate to their powers

**`isClosed_conjugatesOf`**, a lemma, [line 82](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L82).

> A conjugacy class of a compact Hausdorff group is closed.

```lean
lemma isClosed_conjugatesOf (x : K) : IsClosed (conjugatesOf x)
```

**`eq_one_of_eventually_isConj_pow`**, a lemma, [line 92](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L92).

> In a compact Hausdorff group, an element which is conjugate to all its large powers is `1`.
> The powers of the element accumulate at `1` and its conjugacy class is closed, so `1` is one of
> its conjugates.

```lean
lemma eq_one_of_eventually_isConj_pow {x : K} (h : ∀ᶠ n : ℕ in atTop, IsConj x (x ^ n)) :
    x = 1
```

**`MonoidHom.map_eq_one_of_eventually_isConj_pow`**, a lemma, [line 99](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L99).

> A group homomorphism to a compact Hausdorff group sends an element which is conjugate to all
> its large powers to `1`. The homomorphism need not be continuous.

```lean
lemma MonoidHom.map_eq_one_of_eventually_isConj_pow (φ : G →* K) {g : G}
    (h : ∀ᶠ n : ℕ in atTop, IsConj g (g ^ n)) : φ g = 1
```

## B. Transvections are conjugate to their powers

**`Matrix.SpecialLinearGroup.transvection_pow`**, a lemma, [line 119](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L119).

> The `n`-th power of the transvection `1 + b • E i j` is the transvection
> `1 + (n * b) • E i j`.

```lean
lemma transvection_pow {i j : ι} (hij : i ≠ j) (b : F) (n : ℕ) :
    transvection hij b ^ n = transvection hij (n * b)
```

**`Matrix.SpecialLinearGroup.diag2n_mul_transvection_mul_inv`**, a lemma, [line 127](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L127).

> Conjugating the transvection `1 + b • E i j` by the diagonal matrix with entries `a` and
> `a⁻¹` in positions `i` and `j` gives the transvection `1 + (a * a * b) • E i j`.

```lean
lemma diag2n_mul_transvection_mul_inv {i j : ι} (hij : i ≠ j) (a : F) (ha : a ≠ 0) (b : F) :
    diag2n hij a ha * transvection hij b * (diag2n hij a ha)⁻¹ =
      transvection hij (a * a * b)
```

**`Matrix.SpecialLinearGroup.isConj_transvection_pow`**, a lemma, [line 142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L142).

> A transvection is conjugate to its `n`-th power when `n` is a non-zero square of the
> field.

```lean
lemma isConj_transvection_pow {i j : ι} (hij : i ≠ j) (b : F) {n : ℕ} (hn : (n : F) ≠ 0)
    (h : IsSquare (n : F)) : IsConj (transvection hij b) (transvection hij b ^ n)
```

## C. Homomorphisms from the special linear group

**`Matrix.SpecialLinearGroup.map_transvection_eq_one`**, a lemma, [line 163](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L163).

> Over a field of characteristic zero in which every natural number is a square, such as `ℝ`
> or `ℂ`, a group homomorphism from the special linear group to a compact Hausdorff group sends
> every transvection to `1`.

```lean
lemma map_transvection_eq_one (hF : ∀ n : ℕ, IsSquare (n : F)) (φ : SpecialLinearGroup ι F →* K)
    {i j : ι} (hij : i ≠ j) (b : F) : φ (transvection hij b) = 1
```

**`Matrix.SL2.monoidHom_eq_one`**, a lemma, [line 174](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L174).

> Over a field `F` of characteristic zero in which every natural number is a square, such as
> `ℝ` or `ℂ`, every group homomorphism from `SL(2, F)` to a compact Hausdorff group is trivial.
> The homomorphism need not be continuous.

```lean
lemma SL2.monoidHom_eq_one {F K : Type*} [Field F] [CharZero F] [Group K] [TopologicalSpace K]
    [IsTopologicalGroup K] [CompactSpace K] [T2Space K] (hF : ∀ n : ℕ, IsSquare (n : F))
    (φ : SL(2, F) →* K) : φ = 1
```

## D. The unitary group is compact

**`Matrix.isCompact_unitaryGroup`**, a lemma, [line 191](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L191).

> The unitary matrices form a compact set, being closed with entries of modulus at most one.

```lean
lemma isCompact_unitaryGroup : IsCompact (unitaryGroup n 𝕜 : Set (Matrix n n 𝕜))
```

**An instance with no name**, [line 198](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean#L198).

```lean
instance : CompactSpace (unitaryGroup n 𝕜)
```

## Depends on

Its declarations' statements use no declaration of another module with an article here.

## Sources

- [Physlib/Mathematics/ForMathlib/CompactGroupHom.lean at 7e0bd142](https://github.com/leanprover-community/physlib/blob/7e0bd142f6b8a8cb93a262a176659e99affa052e/Physlib/Mathematics/ForMathlib/CompactGroupHom.lean)
