---
catalog: module
lean: Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Parallel, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_lc_l, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Parallel.lc_refl, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_lc_r, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.FullBeta.le_parallel, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Parallel.le_reflTransGen_fullBeta, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.reflTransGen_parallel_fullBeta, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_subst, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_open_close, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_open_out, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.parallel_diamond, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.confluent_parallel, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.confluent_fullBeta
statement: formalized
proof: formalized
---

# β-confluence for the λ-calculus

`Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.FullBetaConfluence`, in [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean), by Chris Henson.

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Parallel` (inductive type, [line 33](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L33))

> A parallel β-reduction step.

```lean
inductive Parallel : Term Var → Term Var → Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_lc_l` (lemma, [line 56](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L56))

> The left side of a parallel reduction is locally closed.

```lean
lemma para_lc_l (step : M ⭢ₚ N) : LC M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Parallel.lc_refl` (lemma, [line 64](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L64))

> Parallel reduction is reflexive for locally closed terms.

```lean
lemma Parallel.lc_refl (M : Term Var) (lc : LC M) : M ⭢ₚ M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_lc_r` (lemma, [line 72](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L72))

> The right side of a parallel reduction is locally closed.

```lean
lemma para_lc_r (step : M ⭢ₚ N) : LC N
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.FullBeta.le_parallel` (lemma, [line 80](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L80))

> The inclusion `(· ⭢βᶠ ·) ≤ (· ⭢ₚ ·)`.

```lean
lemma FullBeta.le_parallel :
    ((· ⭢βᶠ ·) : Term Var → Term Var → Prop) ≤ (· ⭢ₚ ·)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Parallel.le_reflTransGen_fullBeta` (lemma, [line 93](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L93))

> The inclusion `(· ⭢ₚ ·) ≤ (· ↠βᶠ ·)`.

```lean
lemma Parallel.le_reflTransGen_fullBeta :
    ((· ⭢ₚ ·) : Term Var → Term Var → Prop) ≤ (· ↠βᶠ ·)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.reflTransGen_parallel_fullBeta` (theorem, [line 116](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L116))

> Multiple parallel reduction is equal to multiple β-reduction.

```lean
theorem reflTransGen_parallel_fullBeta :
    ((· ↠ₚ ·) : Term Var → Term Var → Prop) = (· ↠βᶠ ·)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_subst` (lemma, [line 124](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L124))

> Parallel reduction respects substitution.

```lean
lemma para_subst (x : Var) (pm : M ⭢ₚ M') (pn : N ⭢ₚ N') : M[x := N] ⭢ₚ M'[x := N']
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_open_close` (lemma, [line 134](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L134))

> Parallel substitution respects closing and opening.

```lean
lemma para_open_close (x y z) (para : M ⭢ₚ M') : M⟦z ↜ x⟧⟦z ↝ fvar y⟧ ⭢ₚ M'⟦z ↜ x⟧⟦z ↝ fvar y⟧
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.para_open_out` (lemma, [line 138](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L138))

> Parallel substitution respects fresh opening.

```lean
lemma para_open_out (L : Finset Var) (mem : ∀ x, x ∉ L → (M ^ fvar x) ⭢ₚ N ^ fvar x)
    (para : M' ⭢ₚ N') : (M ^ M') ⭢ₚ (N ^ N')
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.parallel_diamond` (theorem, [line 147](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L147))

> Parallel reduction has the diamond property.

```lean
theorem parallel_diamond : Diamond ((· ⭢ₚ ·) : Term Var → Term Var → Prop)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.confluent_parallel` (theorem, [line 210](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L210))

> Parallel reduction is confluent.

```lean
theorem confluent_parallel : Confluent ((· ⭢ₚ ·) : Term Var → Term Var → Prop)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.confluent_fullBeta` (theorem, [line 215](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean#L215))

> β-reduction is confluent.

```lean
theorem confluent_fullBeta : Confluent ((· ⭢βᶠ ·) : Term Var → Term Var → Prop)
```

## Depends on

- [Relations: Definitions](../../../../foundations/relation/defs.md)
- [β-reduction for the λ-calculus](fullbeta.md)

## Proof depends on

- [Relations: Confluence](../../../../foundations/relation/confluence.md)

## Sources

- [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean at 82792825](https://github.com/leanprover/cslib/blob/8279282593a9c0903f6632ff173309b06808747f/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/FullBetaConfluence.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.FullBetaConfluence.json)
