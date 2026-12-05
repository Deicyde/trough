---
catalog: module
lean: Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.eq_sizeOf, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.same_fv, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.permute_preserve, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.swap_preserve, Cslib.LambdaCalculus.Named.Untyped.Term.permute_alphaEquiv_of_eqOn_fv, Cslib.LambdaCalculus.Named.Untyped.Term.swap_comp_alphaEquiv_of_notMem_fv, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_swap, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.refl, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.symm, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.rename_preserve, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_congr, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_elim, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.trans, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.rename_non_fv, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_non_fv, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_rename, Cslib.LambdaCalculus.Named.Untyped.Term.Context.complete, Cslib.LambdaCalculus.Named.Untyped.Term.Context.fill_vars, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.context, Cslib.LambdaCalculus.Named.Untyped.Term.Subst.function_to_relation, Cslib.LambdaCalculus.Named.Untyped.Term.subst.non_free, Cslib.LambdaCalculus.Named.Untyped.Term.subst.abs_fresh, Cslib.LambdaCalculus.Named.Untyped.Term.subst.preserve_AlphaEquiv, Cslib.LambdaCalculus.Named.Untyped.Term.Subst.relation_iff_function, Cslib.LambdaCalculus.Named.Untyped.Term.subst.commutativity
statement: formalized
proof: formalized
---

# Properties of α-equivalence

`Cslib.Languages.LambdaCalculus.Named.Untyped.AlphaEquiv`, in [Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean), by Haoxuan Yin, Fabrizio Montesi, Chris Anto Fröschl.

> The untyped λ-calculus, with a named representation of variables. This file contains properties of
> α-equivalence and capture-avoiding substitution.
>
> ## Main results
>
> - `AlphaEquiv.refl`: reflexivity of α-equivalence
> - `AlphaEquiv.symm`: symmetry of α-equivalence
> - `AlphaEquiv.trans`: transitivity of α-equivalence
> - `AlphaEquiv.permute_preserve`: permutations preserve α-equivalence
> - `AlphaEquiv.swap_preserve`: Lemma 6.1 of [Crole2012], swapping preserves α-equivalence
> - `permute_alphaEquiv_of_eqOn_fv`: Lemma 6.2 part 2 of [Crole2012], permutations that agree on the
>   free variables of a term act on it in the same way up to α-equivalence
> - `Subst.relation_iff_function`: the relational and functional definition of capture-avoiding
>   substitution are equivalent, modulo alpha-equivalence
> - `subst.commutativity`: commutativity of substitution, more commonly known as the
>   "substitution lemma" (e.g. in [Barendregt1984])

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.eq_sizeOf` (theorem, [line 43](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L43))

> α-equivalent terms have the same size.

```lean
theorem AlphaEquiv.eq_sizeOf {m n : Term Var} : m =α n → sizeOf m = sizeOf n
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.same_fv` (theorem, [line 54](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L54))

> α-equivalent terms have the same free variables.

```lean
theorem AlphaEquiv.same_fv {m n : Term Var} : m =α n → m.fv = n.fv
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.permute_preserve` (lemma, [line 66](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L66))

> Permutations preserve α-equivalence.

```lean
lemma AlphaEquiv.permute_preserve {m m' : Term Var} (h : m =α m') (π : Equiv.Perm Var) :
    (m.permute π) =α (m'.permute π)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.swap_preserve` (lemma, [line 77](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L77))

> Lemma 6.1 [Crole2012]: Swap (transposition) preserves α-equivalence.

```lean
lemma AlphaEquiv.swap_preserve {m m' : Term Var} {u v : Var} (h : m =α m') :
    (m.swap u v) =α (m'.swap u v)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute_alphaEquiv_of_eqOn_fv` (lemma, [line 86](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L86))

> Lemma 6.2 part 2 [Crole2012]: permutations that agree on the free variables of a term act on
> it in the same way up to α-equivalence. The paper's hypothesis `free(E) ⊆ AS(π, π')` is
> `Set.EqOn π π' m.fv`.

```lean
lemma permute_alphaEquiv_of_eqOn_fv (m : Term Var) (π π' : Equiv.Perm Var)
    (h : Set.EqOn π π' m.fv) : (m.permute π) =α (m.permute π')
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap_comp_alphaEquiv_of_notMem_fv` (lemma, [line 102](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L102))

> Lemma 6.2 part 2 [Crole2012] (specialized).

```lean
lemma swap_comp_alphaEquiv_of_notMem_fv {m : Term Var} {a u z : Var}
    (hu : u ∉ m.fv) (hz : z ∉ m.fv) :
    ((m.swap u a).swap z u) =α (m.swap z a)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_swap` (lemma, [line 111](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L111))

> Renaming the bound variable of an abstraction to a fresh one, by swapping, gives an
> α-equivalent term.

```lean
lemma AlphaEquiv.abs_swap {m : Term Var} {x y : Var} (hy : y ∉ m.fv) :
    (m.abs x) =α ((m.swap x y).abs y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.refl` (theorem, [line 117](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L117))

> Reflexivity of α-equivalence.

```lean
theorem AlphaEquiv.refl (m : Term Var) : m =α m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.symm` (theorem, [line 122](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L122))

> Symmetry of α-equivalence.

```lean
theorem AlphaEquiv.symm {m n : Term Var} : m =α n → n =α m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.rename_preserve` (theorem, [line 132](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L132))

> Renaming α-equivalent terms produces α-equivalent terms.

```lean
theorem AlphaEquiv.rename_preserve (m n : Term Var) (x y : Var) :
    y ∉ m.vars ∪ n.vars → m =α n → (m.rename x y) =α (n.rename x y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_congr` (lemma, [line 139](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L139))

```lean
lemma AlphaEquiv.abs_congr {m m' : Term Var} {x : Var} (h : m =α m') :
    (Term.abs x m) =α (Term.abs x m')
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_elim` (theorem, [line 152](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L152))

> Elimination rule for α-equivalence of abstractions.
> It states that if two abstractions are α-equivalent,
> then their bodies can be renamed to ``any'' fresh variable y and remain α-equivalent.
> This is sometimes easier to use than using by_cases on the equivalence,
> which can only produce the claim for ``some'' fresh y.

```lean
theorem AlphaEquiv.abs_elim {m1 m2 : Term Var} {x1 x2 y : Var} :
    y ∉ m1.vars ∪ m2.vars ∪ {x1, x2} → (Term.abs x1 m1) =α (Term.abs x2 m2) →
    (m1.rename x1 y) =α (m2.rename x2 y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.trans` (theorem, [line 165](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L165))

> Transitivity of α-equivalence.

```lean
theorem AlphaEquiv.trans {m n p : Term Var} : m =α n → n =α p → m =α p
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.rename_non_fv` (theorem, [line 197](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L197))

> Renaming a non-free variable results in an α-equivalent term

```lean
theorem AlphaEquiv.rename_non_fv {m : Term Var} {x y : Var} : x ∉ m.fv → y ∉ m.vars →
    m =α (m.rename x y)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_non_fv` (theorem, [line 206](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L206))

> Abstracting over an arbitrary non-free variable results in the same term,
> modulo α-equivalence.

```lean
theorem AlphaEquiv.abs_non_fv {m1 m2 : Term Var} {x1 x2 : Var} :
    m1 =α m2 → x1 ∉ m1.fv → x2 ∉ m2.fv → (Term.abs x1 m1) =α (Term.abs x2 m2)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.abs_rename` (theorem, [line 215](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L215))

> Renaming an abstraction leads to an α-equivalent term.

```lean
theorem AlphaEquiv.abs_rename {m : Term Var} {x y : Var} :
    y ∉ m.vars ∪ {x} → (Term.abs x m) =α (Term.abs y (m.rename x y))
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Context.complete` (theorem, [line 224](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L224))

> Any `Term` can be obtained by filling a `Context` with a variable. This proves that `Context`
> completely captures the syntax of terms.

```lean
theorem Context.complete (m : Term Var) : ∃ (c : Context Var) (x : Var), m = (c.fill (var x))
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Context.fill_vars` (theorem, [line 238](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L238))

> The set of variables after filling a context.

```lean
theorem Context.fill_vars {c : Context Var} {m : Term Var} : (c.fill m).vars = c.vars ∪ m.vars
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv.context` (theorem, [line 242](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L242))

> α-equivalence is preserved under context filling.

```lean
theorem AlphaEquiv.context {m n : Term Var} {c : Context Var} :
    m =α n → (c.fill m) =α (c.fill n)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Subst.function_to_relation` (theorem, [line 253](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L253))

> The functional definition of substitution satisfies the relational definition of substitution.

```lean
theorem Subst.function_to_relation {m r : Term Var} {x : Var} : m.Subst x r (m[x := r])
```

`Cslib.LambdaCalculus.Named.Untyped.Term.subst.non_free` (theorem, [line 277](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L277))

> Substituting a non-free variable has no effect.

```lean
theorem subst.non_free {m r : Term Var} {x : Var} : x ∉ m.fv → (m[x := r]) =α m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.subst.abs_fresh` (theorem, [line 385](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L385))

> Modulo α-equivalence, substituting an abstraction falls back to the fresh variable case only.
> With this lemma, the three cases in the definition of subst can be reduced to one.

```lean
theorem subst.abs_fresh {m r : Term Var} {x y z : Var} : z ∉ m.vars ∪ r.vars ∪ {x, y} →
    ((Term.abs y m)[x := r]) =α (Term.abs z ((m.rename y z)[x := r]))
```

`Cslib.LambdaCalculus.Named.Untyped.Term.subst.preserve_AlphaEquiv` (theorem, [line 390](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L390))

> Substituting α-equivalent terms produces α-equivalent terms.

```lean
theorem subst.preserve_AlphaEquiv {m m' r r' : Term Var} {x : Var} :
    m =α m' → r =α r' → (m[x := r]) =α (m'[x := r'])
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Subst.relation_iff_function` (theorem, [line 408](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L408))

> The relational definition of substitution coincides with the functional definition of
> substitution, modulo α-equivalence.

```lean
theorem Subst.relation_iff_function {m n r : Term Var} {x : Var} :
    m.Subst x r n ↔ n =α (m[x := r])
```

`Cslib.LambdaCalculus.Named.Untyped.Term.subst.commutativity` (theorem, [line 430](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean#L430))

> Commutativity of substitution (a.k.a. the substitution lemma)

```lean
theorem subst.commutativity {m r1 r2 : Term Var} {x y : Var} :
    x ∉ r2.fv ∪ {y} → ((m[x := r1])[y := r2]) =α ((m[y := r2])[x := (r1[y := r2])])
```

## Depends on

- [λ-calculus (Named/Untyped/Basic)](basic.md)

## Proof depends on

- [Properties of rename and permute](rename.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/AlphaEquiv.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Named.Untyped.AlphaEquiv.json)
