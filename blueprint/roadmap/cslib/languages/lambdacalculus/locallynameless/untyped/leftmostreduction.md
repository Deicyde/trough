---
catalog: module
lean: Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaNormal, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaNormal.app_inv, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaNormal.abs_open, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_isAbs_r, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_app_l_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaAt.app_r_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_app_r_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_app_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.of_cbn, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_lc_r, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_abs_close, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_abs_cong, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.of_standard, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.normalization
statement: formalized
proof: formalized
---

# The Leftmost Reduction Theorem

`Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.LeftmostReduction`, in [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean), by Maximiliano Onofre Martínez.

> ## Reference
>
> * [M. Copes, *A machine-checked proof of the Standardization Theorem in λ-calculus*][Copes2018]

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaNormal` (definition, [line 35](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L35))

> A term is in normal form when it contains no β-redexes.

```lean
def BetaNormal (m : Term Var) : Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost` (abbreviation, [line 39](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L39))

> Leftmost reduction: a β-reduction contracting the redex at position 0.

```lean
abbrev Leftmost : Term Var → Term Var → Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaNormal.app_inv` (lemma, [line 45](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L45))

> In a normal-form application, both sides are normal and the operator is not an
> abstraction.

```lean
lemma BetaNormal.app_inv (h : BetaNormal (app L M)) :
    ¬IsAbs L ∧ BetaNormal L ∧ BetaNormal M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaNormal.abs_open` (lemma, [line 50](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L50))

> The body of a normal-form abstraction opens to a normal form.

```lean
lemma BetaNormal.abs_open {x : Var} (h : BetaNormal (abs M)) : BetaNormal (M ^ fvar x)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_isAbs_r` (lemma, [line 55](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L55))

> Leftmost reduction preserves being an abstraction.

```lean
lemma Leftmost.steps_isAbs_r (h : M ↠ℓ N) (ha : IsAbs M) : IsAbs N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_app_l_cong` (lemma, [line 61](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L61))

> Left congruence for leftmost reduction, provided the target is not an abstraction.

```lean
lemma Leftmost.steps_app_l_cong (h : L ↠ℓ L') (hna : ¬IsAbs L') :
    app L M ↠ℓ app L' M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.BetaAt.app_r_cong` (lemma, [line 70](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L70))

> Reducing the operand across a non-abstraction normal form keeps the position.

```lean
lemma BetaAt.app_r_cong (h : BetaAt i M M') (hL : BetaNormal L) (hna : ¬IsAbs L) :
    BetaAt i (app L M) (app L M')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_app_r_cong` (lemma, [line 77](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L77))

> Right congruence for leftmost reduction, provided the operator is a non-abstraction
> normal form.

```lean
lemma Leftmost.steps_app_r_cong (h : M ↠ℓ M') (hL : BetaNormal L) (hna : ¬IsAbs L) :
    app L M ↠ℓ app L M'
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_app_cong` (lemma, [line 85](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L85))

> Congruence for leftmost reduction on applications whose reduced operator is a
> non-abstraction normal form.

```lean
lemma Leftmost.steps_app_cong (hL : L ↠ℓ L') (hM : M ↠ℓ M')
    (hnf : BetaNormal L') (hna : ¬IsAbs L') : app L M ↠ℓ app L' M'
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.of_cbn` (lemma, [line 90](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L90))

> Call-by-Name reduction is contained in leftmost reduction.

```lean
lemma Leftmost.of_cbn (h : M ↠ₙ N) : M ↠ℓ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_lc_r` (lemma, [line 98](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L98))

> Leftmost reduction preserves local closure.

```lean
lemma Leftmost.steps_lc_r (h : M ↠ℓ M') (lc : LC M) : LC M'
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_abs_close` (lemma, [line 104](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L104))

> Leftmost reduction is preserved by closing a variable and abstracting.

```lean
lemma Leftmost.steps_abs_close {x : Var} (h : M ↠ℓ M') (lc : LC M) :
    (M⟦0 ↜ x⟧.abs) ↠ℓ (M'⟦0 ↜ x⟧.abs)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.steps_abs_cong` (lemma, [line 111](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L111))

> Cofinite congruence rule for leftmost reduction under an abstraction.

```lean
lemma Leftmost.steps_abs_cong (xs : Finset Var)
    (cofin : ∀ x ∉ xs, (M ^ fvar x) ↠ℓ (M' ^ fvar x)) (lc : LC (abs M)) :
    abs M ↠ℓ abs M'
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.of_standard` (theorem, [line 121](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L121))

> A standard reduction to a normal form is a leftmost reduction.

```lean
theorem Leftmost.of_standard (h : M ⭢ₛ N) (hn : BetaNormal N) : M ↠ℓ N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Leftmost.normalization` (theorem, [line 139](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean#L139))

> The leftmost reduction theorem: if a term β-reduces to a normal form, then leftmost
> reduction reaches it.

```lean
theorem Leftmost.normalization (lc : LC M) (h : M ↠βᶠ N) (hn : BetaNormal N) : M ↠ℓ N
```

## Depends on

- [Standard Reduction and the Standardization Theorem](standardreduction.md)

## Sources

- [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LeftmostReduction.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.LeftmostReduction.json)
