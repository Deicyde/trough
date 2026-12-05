---
catalog: module
lean: Cslib.LambdaCalculus.Named.Untyped.Term, Cslib.LambdaCalculus.Named.Untyped.Term.induction_by_sizeOf, Cslib.LambdaCalculus.Named.Untyped.Term.fv, Cslib.LambdaCalculus.Named.Untyped.Term.bv, Cslib.LambdaCalculus.Named.Untyped.Term.vars, Cslib.LambdaCalculus.Named.Untyped.Term.vars_eq_fv_union_bv, Cslib.LambdaCalculus.Named.Untyped.Term.rename, Cslib.LambdaCalculus.Named.Untyped.Term.permute, Cslib.LambdaCalculus.Named.Untyped.Term.swap, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv, Cslib.LambdaCalculus.Named.Untyped.Term.instHasAlphaEquivTerm, Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv_def, Cslib.LambdaCalculus.Named.Untyped.Term.Subst, Cslib.LambdaCalculus.Named.Untyped.Term.rename_eq_sizeOf, Cslib.LambdaCalculus.Named.Untyped.Term.subst, Cslib.LambdaCalculus.Named.Untyped.Term.instHasSubstitutionTerm, Cslib.LambdaCalculus.Named.Untyped.Term.subst_def, Cslib.LambdaCalculus.Named.Untyped.Term.Context, Cslib.LambdaCalculus.Named.Untyped.Term.Context.fill, Cslib.LambdaCalculus.Named.Untyped.Term.Context.vars
statement: formalized
proof: formalized
---

# λ-calculus (Named/Untyped/Basic)

`Cslib.Languages.LambdaCalculus.Named.Untyped.Basic`, in [Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean), by Fabrizio Montesi, Haoxuan Yin.

> The untyped λ-calculus, with a named representation of variables. This file contains the definitions
> of α-equivalence and capture-avoiding substitution.
>
> ## References
>
> * [H. Barendregt, *Introduction to Lambda Calculus*][Barendregt1984]
> * Definition of α-equivalence [M. Gabbay and A. Pitts, *A New Approach to Abstract Syntax with
>   Variable Binding*][Gabbay2002]
> * [Roy L. Crole, *Alpha equivalence equalities*][Crole2012] - the `AlphaEquiv` definition
>   corresponds to Definition 3.1 (∼p) in this paper

`Cslib.LambdaCalculus.Named.Untyped.Term` (inductive type, [line 38](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L38))

> Syntax of terms.

```lean
inductive Term (Var : Type u) : Type u where
  | var (x : Var)
  | abs (x : Var) (m : Term Var)
  | app (m n : Term Var)
deriving DecidableEq
```

`Cslib.LambdaCalculus.Named.Untyped.Term.induction_by_sizeOf` (theorem, [line 48](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L48))

> Strong induction on the size of a term.

```lean
theorem induction_by_sizeOf {C : Term Var → Prop}
    (step : ∀ m : Term Var, (∀ m1 : Term Var, sizeOf m1 < sizeOf m → C m1) → C m) :
    ∀ m : Term Var, C m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.fv` (definition, [line 55](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L55))

> Free variables.

```lean
def fv : Term Var → Finset Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.bv` (definition, [line 62](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L62))

> Bound variables.

```lean
def bv : Term Var → Finset Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.vars` (definition, [line 69](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L69))

> Variable names (free and bound) in a term.

```lean
def vars : Term Var → Finset Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.vars_eq_fv_union_bv` (theorem, [line 75](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L75))

> A variable in a term is either free or bound.

```lean
theorem vars_eq_fv_union_bv {m : Term Var} : m.vars = m.fv ∪ m.bv
```

`Cslib.LambdaCalculus.Named.Untyped.Term.rename` (definition, [line 81](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L81))

> Variable renaming, applying to both free and bound variables.
> `m.rename x y` changes all occurrences of `x` into `y` in `m`.

```lean
def rename (m : Term Var) (x y : Var) : Term Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.permute` (definition, [line 91](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L91))

> The action `π · E` of a permutation on a term, as used in [Crole2012].
>
> Since some lemmas in section 6 are proven for general permutations, we have to introduce
> this notion here as well and derive the special case using `swap` accordingly.

```lean
def permute (m : Term Var) (π : Equiv.Perm Var) : Term Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.swap` (definition, [line 102](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L102))

> The action of the transposition `(x y)` on a term: simultaneously swaps all occurrences
> of `x` and `y`. Corresponds to `(x y) · E` in [Crole2012] (Section 2).
>
> `swap` is one special case of a permutation: the transposition that exchanges exactly two atoms
> a and b and fixes everything else.

```lean
def swap (m : Term Var) (x y : Var) : Term Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv` (inductive type, [line 110](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L110))

> **Definition 3.1** [Crole2012]: `∼p` - α-equivalence via permutation (swapping) with
> non-occurrence side condition.
>
> This definition is analogous to the definition of α-equivalence for λ-expressions in
> [Gabbay2002] (Section 2, page 3). The `abs` rule uses the `rename` operation, which
> coincides with `swap` when the witness variable `y` does not occur in the term.

```lean
inductive AlphaEquiv : Term Var → Term Var → Prop where
  | var {x} : AlphaEquiv (var x) (var x)
  | abs {y x1 x2 m1 m2} : y ∉ m1.vars ∪ m2.vars ∪ {x1, x2} →
    AlphaEquiv (m1.rename x1 y) (m2.rename x2 y) → AlphaEquiv (abs x1 m1) (abs x2 m2)
  | app {m1 n1 m2 n2} : AlphaEquiv m1 n1 → AlphaEquiv m2 n2 → AlphaEquiv (app m1 m2) (app n1 n2)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.instHasAlphaEquivTerm` (instance, [line 117](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L117))

> Instance for the notation `m =α n`.

```lean
instance instHasAlphaEquivTerm : HasAlphaEquiv (Term Var)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.AlphaEquiv_def` (theorem, [line 122](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L122))

> Allow grind to recognise the notation of α-equivalence.

```lean
theorem AlphaEquiv_def (m n : Term Var) : m =α n ↔ AlphaEquiv m n
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Subst` (inductive type, [line 126](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L126))

> Capture-avoiding substitution, as an inference system.

```lean
inductive Subst : Term Var → Var → Term Var → Term Var → Prop where
  | varHit {x r} : (var x).Subst x r r
  | varMiss {x y r} : y ≠ x → (var y).Subst x r (var y)
  | absShadow {x m r} : (abs x m).Subst x r (abs x m)
  | absIn {x y m r m'} : y ∉ r.fv ∪ {x} → m.Subst x r m' → (abs y m).Subst x r (abs y m')
  | app {m n x r m' n'} : m.Subst x r m' → n.Subst x r n' → (app m n).Subst x r (app m' n')
  | alpha {m m' r r' n n' x} : m =α m' → r =α r' → n =α n' → Subst m x r n → m'.Subst x r' n'
```

`Cslib.LambdaCalculus.Named.Untyped.Term.rename_eq_sizeOf` (theorem, [line 136](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L136))

> Renaming preserves size.

```lean
theorem rename_eq_sizeOf {m : Term Var} {x y : Var} : sizeOf (m.rename x y) = sizeOf m
```

`Cslib.LambdaCalculus.Named.Untyped.Term.subst` (definition, [line 142](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L142))

> Capture-avoiding substitution. `m.subst x r` replaces the free occurrences of variable `x`
> in `m` with `r`.

```lean
def subst [HasFresh Var] (m : Term Var) (x : Var) (r : Term Var) :
    Term Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.instHasSubstitutionTerm` (instance, [line 159](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L159))

> `Term.subst` is a substitution for λ-terms. Gives access to the notation `m[x := n]`.

```lean
instance instHasSubstitutionTerm [HasFresh Var] :
    HasSubstitution (Term Var) Var (Term Var)
```

`Cslib.LambdaCalculus.Named.Untyped.Term.subst_def` (theorem, [line 165](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L165))

> Allow grind to recognise the notation of substitution.

```lean
theorem subst_def [HasFresh Var] (m r : Term Var) (x : Var) : m[x := r] = m.subst x r
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Context` (inductive type, [line 169](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L169))

> Contexts.

```lean
inductive Context (Var : Type u) : Type u where
  | hole
  | abs (x : Var) (c : Context Var)
  | appL (c : Context Var) (m : Term Var)
  | appR (m : Term Var) (c : Context Var)
deriving DecidableEq
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Context.fill` (definition, [line 177](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L177))

> Replaces the hole in a `Context` with a `Term`.

```lean
def Context.fill (c : Context Var) (m : Term Var) : Term Var
```

`Cslib.LambdaCalculus.Named.Untyped.Term.Context.vars` (definition, [line 185](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean#L185))

> Variables (both free and bound) in a context.

```lean
def Context.vars : Context Var → Finset Var
```

## Depends on

- [HasFresh](../../../../foundations/data/hasfresh.md)
- [HasAlphaEquiv](../../../../foundations/syntax/hasalphaequiv.md)
- [HasSubstitution](../../../../foundations/syntax/hassubstitution.md)

## Sources

- [Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean at 63e8565c](https://github.com/leanprover/cslib/blob/63e8565ceb0f89a64f8323371b8d014c39eadd7a/Cslib/Languages/LambdaCalculus/Named/Untyped/Basic.lean)
- [Declaration ledger](../../../../../../sources/cslib/Cslib.Languages.LambdaCalculus.Named.Untyped.Basic.json)
