---
catalog: module
lean: Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.LcAt, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.depth, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.strong_ind_on_depth, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.depth_openRec_fvar_eq_depth, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.depth_open_fvar_eq_depth, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_le, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_openRec_iff_lcAt, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_open_fvar_iff_lcAt, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.LC, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Value, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.IsAbs, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_iff_LC, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_openRec_lcAt, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.open_abs_lc, Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_openRec_above_lcAt
statement: formalized
proof: formalized
---

# LcAt

`Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.LcAt`, in [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean), by Elimia (Sehun Kim).

> Alternative Definitions for LC:
>
> This module defines `LcAt k M`, a more general definition of local closure.
> Intuitively, `LcAt k M` means that “t is closed at level k". When k = 0, this is
> equivalent to `LC`, as shown in `lcAt_iff_LC`.
>
> ## References
>
> * [A. Chargueraud, *The Locally Nameless Representation*][Chargueraud2012]

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.LcAt` (definition, [line 35](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L35))

> `LcAt k M` is satisfied when all bound indices of M are smaller than `k`.

```lean
def LcAt (k : ℕ) : Term Var → Bool
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.depth` (definition, [line 43](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L43))

> `depth` counts the maximum number of the lambdas that are enclosing variables.

```lean
def depth : Term Var → ℕ
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.strong_ind_on_depth` (lemma, [line 51](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L51))

```lean
protected lemma strong_ind_on_depth
    (P : Term Var → Prop) (bvar : ∀ i, P (bvar i)) (fvar : ∀ x, P (fvar x))
    (app : ∀ M N, P M → P N → P (app M N))
    (abs : ∀ M, P M → (∀ N, N.depth ≤ M.depth → P N) → P M.abs)
    (M : Term Var) : P M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.depth_openRec_fvar_eq_depth` (lemma, [line 65](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L65))

> The depth of the lambda expression doesn't change by opening at i-th bound variable
> for some free variable.

```lean
lemma depth_openRec_fvar_eq_depth (M : Term Var) (x : Var) (i : ℕ) :
    (M⟦i ↝ fvar x⟧).depth = M.depth
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.depth_open_fvar_eq_depth` (theorem, [line 70](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L70))

> The depth of the lambda expression doesn't change by opening for some free variable.

```lean
theorem depth_open_fvar_eq_depth (M : Term Var) (x : Var) : depth (M ^ fvar x) = depth M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_le` (lemma, [line 73](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L73))

```lean
lemma lcAt_le (M : Term Var) (i j : ℕ) (h : i ≤ j) (lc : LcAt i M) : LcAt j M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_openRec_iff_lcAt` (theorem, [line 77](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L77))

```lean
theorem lcAt_openRec_iff_lcAt (M N : Term Var) (i : ℕ) (h : LcAt i N) :
    LcAt i (M⟦i ↝ N⟧) = LcAt (i + 1) M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_open_fvar_iff_lcAt` (theorem, [line 86](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L86))

> Opening for some free variable is locally closed if and only if `M` is `LcAt 1`.

```lean
theorem lcAt_open_fvar_iff_lcAt (M : Term Var) (x : Var) : LcAt 0 (M ^ fvar x) = LcAt 1 M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.LC` (inductive type, [line 90](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L90))

> Locally closed terms.

```lean
inductive LC : Term Var → Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.Value` (inductive type, [line 98](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L98))

> Values are irreducible terms.

```lean
inductive Value : Term Var → Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.IsAbs` (inductive type, [line 103](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L103))

> `IsAbs m` holds when `m` is an abstraction.

```lean
inductive IsAbs : Term Var → Prop
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_iff_LC` (theorem, [line 113](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L113))

> `M` is `LcAt 0` if and only if `M` is locally closed.

```lean
theorem lcAt_iff_LC (M : Term Var) [HasFresh Var] : LcAt 0 M ↔ M.LC
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_openRec_lcAt` (lemma, [line 136](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L136))

> Opening for some term at i-th bound variable increments `LcAt` by one

```lean
lemma lcAt_openRec_lcAt (M N : Term Var) (i : ℕ) :
    LcAt i (M⟦i ↝ N⟧) → LcAt (i + 1) M
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.open_abs_lc` (lemma, [line 142](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L142))

> When `M ^ N` is locally closed, then `M.abs` is locally closed. This is proven by translating LC
> to LcAt, applying lcAt_openRec_lcAt, then translating back to LC

```lean
lemma open_abs_lc [HasFresh Var] {M N : Term Var} (hlc : LC (M ^ N)) : LC (M.abs)
```

`Cslib.LambdaCalculus.LocallyNameless.Untyped.Term.lcAt_openRec_above_lcAt` (lemma, [line 146](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean#L146))

```lean
lemma lcAt_openRec_above_lcAt (M N : Term Var) (i j : ℕ) (h : i ≤ j) (lc : LcAt i M) :
    M⟦j ↝ N⟧ = M
```

## Depends on

- [HasFresh](../../../../foundations/data/hasfresh.md)
- [λ-calculus (LocallyNameless/Untyped/Basic)](basic.md)

## Sources

- [Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean at f93429fc](https://github.com/leanprover/cslib/blob/f93429fcd5d6efdb7ebc76456201630594ff5db7/Cslib/Languages/LambdaCalculus/LocallyNameless/Untyped/LcAt.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.LocallyNameless.Untyped.LcAt.json)
